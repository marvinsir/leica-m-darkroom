#!/usr/bin/env python3
"""Measure portable LUT approximation capacity offline; never write an UPD.

Input reference is the project's display-referred sRGB LUT, not raw CCD values.
The two Q13 matrices and shared 2048-entry tone curve are a research analogue
of the upstream colour stage. Residuals here use INPUT sRGB coordinates;
upstream's actual correction stage has a different index, encoding and order.
No result from this script can be inserted into camera firmware.
"""
import argparse
import hashlib
import json
import sys
import zipfile
from pathlib import Path

import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from build import load_looks, SOURCE

def srgb_decode(x):
    return np.where(x <= .04045, x/12.92, ((x+.055)/1.055)**2.4)

def srgb_encode(x):
    return np.where(x <= .0031308, x*12.92, 1.055*np.maximum(x,0)**(1/2.4)-.055)

def grid(n):
    # .cube red fastest, then green, then blue.
    b,g,r = np.meshgrid(*([np.linspace(0,1,n)]*3), indexing="ij")
    return np.stack((r,g,b),axis=-1)

def sample(cube, rgb):
    n = len(cube)
    xyz = np.clip(rgb,0,1)*(n-1)
    i = np.minimum(xyz.astype(int),n-2)
    f = xyz-i
    out = np.zeros_like(rgb,dtype=float)
    for dr in (0,1):
        for dg in (0,1):
            for db in (0,1):
                w=(f[...,0] if dr else 1-f[...,0])*(f[...,1] if dg else 1-f[...,1])*(f[...,2] if db else 1-f[...,2])
                out += w[...,None]*cube[i[...,2]+db,i[...,1]+dg,i[...,0]+dr]
    return out

def fit(cube):
    diag = cube[np.arange(33),np.arange(33),np.arange(33)].mean(-1)
    # Set a shared monotonic response by averaging the neutral axis.
    curve = np.maximum.accumulate(np.interp(np.linspace(0,1,2048), srgb_decode(np.linspace(0,1,33)),diag))
    tq = np.rint(np.clip(curve,0,1)*255).astype(np.uint8)
    # Allow channel-dependent colour at neutral using a pair of matrices.
    # Inverse tone is only used for the estimate; repeated output levels are
    # averaged and the black/white endpoints are fixed.
    levels, ix, count=np.unique(tq,return_index=True,return_counts=True)
    lin=(ix+(count-1)/2)/2047
    lin[0]=0;lin[-1]=1
    x=grid(33).reshape(-1,3)
    xl=srgb_decode(x)
    y=cube.reshape(-1,3)
    inv=np.interp(255*y,levels,lin)
    # Continuous piecewise matrix: extra column max(G-R,0). Quantization is
    # constrained by the camera research's signed Q13 and positive row sums.
    diff=np.maximum(xl[:,1]-xl[:,0],0)
    a=np.column_stack([xl,diff])
    coeff=np.linalg.lstsq(a,inv,rcond=None)[0].T
    q=np.rint(8192*coeff).astype(np.int64)
    def matrices(q):
        m0=q[:,:3].copy()
        m1=m0.copy()
        m1[:,0]-=q[:,3]
        m1[:,1]+=q[:,3]
        return np.stack([m0,m1])
    while True:
        m=matrices(q)
        if abs(m).max()<32768 and np.maximum(m,0).sum(-1).max()<32768:
            break
        q=np.rint(q*.95).astype(np.int64)
    return m,tq

def base_predict(rgb,m,t):
    lin=srgb_decode(rgb)
    out=np.where((lin[...,1]>lin[...,0])[...,None],lin @ (m[1].T/8192),lin @ (m[0].T/8192))
    out=np.clip(out,0,1)
    return np.interp(out*2047,np.arange(2048),t)/255

def metrics(pred,target):
    e=np.abs(pred-target)*255
    return dict(mean_channel=round(float(e.mean()),4),p95_channel=round(float(np.percentile(e,95)),4),
                max_channel=round(float(e.max()),4),rmse=round(float(np.sqrt((e**2).mean())),4))

def report(title,cube,seed):
    m,t=fit(cube)
    g=grid(17)
    residual=np.rint((sample(cube,g)-base_predict(g,m,t))*255)
    clipped=int(np.count_nonzero((residual<-127)|(residual>127)))
    dq=np.clip(residual,-127,127).astype(np.int8)
    # Holdout grid excludes the 17^3 training coordinates and uses neutral,
    # shadow and randomly sampled sRGB values in addition.
    rng=np.random.default_rng(seed)
    x=np.concatenate([rng.random((65536,3)),rng.random((8192,3))**3,
       np.repeat(np.linspace(0,1,257)[:,None],3,axis=1),
       (grid(32).reshape(-1,3))])
    y=sample(cube,x)
    p=base_predict(x,m,t)
    corrected=np.clip(p+sample(dq,x)/255,0,1)
    assert np.isfinite(corrected).all()
    assert np.all(np.diff(t.astype(int))>=0)
    assert np.max(np.abs(m))<32768 and np.maximum(m,0).sum(-1).max()<32768
    # The join stays exactly continuous with quantized coefficients.
    assert np.array_equal(m[0,:,0]+m[0,:,1],m[1,:,0]+m[1,:,1])
    return {
        "look":title,"matrix_only":metrics(p,y),"with_17_cube_residual":metrics(corrected,y),
        "signed_residual_clipped_channels":clipped,
        "maximum_residual_code":int(np.abs(dq.astype(int)).max()),
        "nominal_payload_bytes":int(m.size*2+t.size+dq.size),
        "q13_matrices":m.tolist(),"tone_u8":t.tolist(),
        "residual_i8_sha256":hashlib.sha256(dq.tobytes()).hexdigest(),
    }

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("source",type=Path)
    p.add_argument("--report",type=Path,required=True)
    a=p.parse_args()
    if hashlib.sha256(a.source.read_bytes()).hexdigest()!=SOURCE:
        p.error("Use the pinned 1.6.0 source archive")
    with zipfile.ZipFile(a.source) as z:
        looks=load_looks(z)
    reports=[report(title,cube,20261227) for title,cube in looks]
    a.report.write_text(json.dumps({"status":"offline-sRGB-only; not camera tables","source_sha256":SOURCE,
        "test_points_per_look":65536+8192+257+32**3,"looks":reports},indent=2,ensure_ascii=False)+"\n")
    print("Look | matrix / curve MAE | + residual MAE | + residual p95 | + residual max | clipped channels")
    for r in reports:
        print(r["look"],r["matrix_only"]["mean_channel"],r["with_17_cube_residual"]["mean_channel"],
            r["with_17_cube_residual"]["p95_channel"],r["with_17_cube_residual"]["max_channel"],r["signed_residual_clipped_channels"],sep=" | ")

if __name__=="__main__":
    main()
