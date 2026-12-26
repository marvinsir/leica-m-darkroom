#!/usr/bin/env python3
"""Fit an owned Darkroom LUT to the upstream M9 JPEG YCbCr correction stage.

Input is RGB8 AFTER the camera's matrix and tone curve. This is not raw
calibration and is not an UPD builder. Use the camera's 9x13x13, packed u32
node layout and four-node tetrahedral interpolation with 1/16 fractions.
Reference: LiJianle/leica-m9 tools/lookfix.py step 49, MIT.
"""
import argparse
import hashlib
import json
import sys
import zipfile
from pathlib import Path

import numpy as np
from scipy import sparse
from scipy.optimize import lsq_linear

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from build import load_looks, SOURCE
from fit_looks import sample, grid, metrics

SHAPE = (9, 13, 13)
COUNT = int(np.prod(SHAPE))
# Exact fixed-point thumbnail colour coefficients from upstream.
YCC = np.array([[4899,9617,1868],[-2765,-5427,8192],[8192,-6860,-1332]],dtype=np.int64)
BACK = np.array([[0,22970],[-5638,-11700],[29032,0]],dtype=np.int64)
OFF = np.array([32,64,64],dtype=np.int64)
MIN=-OFF
MAX=OFF-1

def coordinates(rgb):
    s = np.asarray(rgb,dtype=np.int64) @ YCC.T
    return np.minimum((s[:,0]+1024)>>11,2047), ((s[:,1:]+2048)>>12)+512

def tetra(y8,c4):
    """Return exact node indices and weights (integers summing to 16)."""
    c4=np.clip(c4-128,0,767)
    node=(y8>>8)*169+(c4[:,0]>>6)*13+(c4[:,1]>>6)
    f=np.column_stack([((y8>>4)&15),((c4[:,0]>>2)&15),((c4[:,1]>>2)&15)])
    strides=np.array([169,13,1])
    # Upstream sorts packed fractions with byte-stride as tie break.
    order=np.argsort(-(f*1024+strides),axis=1)
    sf=np.take_along_axis(f,order,axis=1)
    step=strides[order]
    nodes=np.column_stack([node,node[:,None]+np.cumsum(step,axis=1)])
    weights=np.column_stack([16-sf[:,0],sf[:,0]-sf[:,1],sf[:,1]-sf[:,2],sf[:,2]])
    assert nodes.min()>=0 and nodes.max()<COUNT
    assert (weights>=0).all() and (weights.sum(axis=1)==16).all()
    return nodes,weights

def design(rgb):
    nodes,weights=tetra(*coordinates(rgb))
    return sparse.csr_matrix((weights.ravel()/16,(np.repeat(np.arange(len(rgb)),4),nodes.ravel())),shape=(len(rgb),COUNT))

def correction(rgb,table):
    """Exact upstream thumbnail formula, including quantised fractions and rounding."""
    t=np.asarray(table,dtype=np.int64).reshape(COUNT,3)
    nodes,w=tetra(*coordinates(rgb))
    d=(np.sum(t[nodes]*w[...,None],axis=1)+8)>>4
    return np.clip(rgb+d[:,0,None]+((d[:,1:]@BACK.T+8192)>>14),0,255)

def ycc_planes(rgb):
    return ((np.asarray(rgb,dtype=np.int64)@YCC.T+8192)>>14)+[0,128,128]

def fit(cube,seed):
    rng=np.random.default_rng(seed)
    rgb=np.concatenate([np.rint(grid(33).reshape(-1,3)*255).astype(np.int64),
        rng.integers(0,256,(24000,3)),np.repeat(np.arange(256)[:,None],3,axis=1)])
    target=np.rint(sample(cube,rgb/255)*255).astype(np.int64)
    d=(target-rgb) @ YCC.T /16384
    A=design(rgb)
    # Light smoothness penalty over neighbouring nodes; regularizes nodes
    # outside the reachable RGB gamut, which otherwise have no samples.
    ix=np.arange(COUNT).reshape(SHAPE)
    edges=[]
    for axis in range(3):
        a=np.take(ix,np.arange(SHAPE[axis]-1),axis=axis).ravel()
        b=np.take(ix,np.arange(1,SHAPE[axis]),axis=axis).ravel()
        edges.extend(zip(a,b))
    n=len(edges)
    reg=sparse.csr_matrix((np.tile([.2,-.2],n),(np.repeat(np.arange(n),2),np.array(edges).ravel())),shape=(n,COUNT))
    A=sparse.vstack([A,reg,sparse.eye(COUNT)*.02],format="csr")
    d=np.vstack([d,np.zeros((n+COUNT,3))])
    fitted=[]
    for ch in range(3):
        result=lsq_linear(A,d[:,ch],bounds=(MIN[ch],MAX[ch]),lsmr_tol=1e-6,tol=1e-6,max_iter=80)
        if not result.success:
            raise RuntimeError("bounded least squares did not converge: "+result.message)
        fitted.append(np.clip(np.rint(result.x),MIN[ch],MAX[ch]).astype(np.int64))
    return np.column_stack(fitted)

def pack(table):
    u=table+OFF
    assert np.all(u>=0) and np.all(u<=2*OFF-1)
    words=(u[:,0]<<22)|(u[:,1]<<11)|u[:,2]
    return words.astype("<u4").tobytes()

def unpack(blob):
    assert len(blob)==COUNT*4
    w=np.frombuffer(blob,"<u4").astype(np.int64)
    assert not (w&~(63<<22|127<<11|127)).any()
    return np.column_stack([w>>22,(w>>11)&127,w&127])-OFF

def evaluate(cube,table):
    rng=np.random.default_rng(20261228)
    groups={
        "uniform_RGB8":rng.integers(0,256,(65536,3)),
        "shadows":np.rint(rng.random((8192,3))**3*255).astype(np.int64),
        "neutral_ramp":np.repeat(np.arange(256)[:,None],3,axis=1),
        "saturated_grid":np.rint(grid(32).reshape(-1,3)*255).astype(np.int64),
    }
    out={}
    for k,rgb in groups.items():
        target=np.rint(sample(cube,rgb/255)*255)
        pred=correction(rgb,table)
        out[k]={"uncorrected":metrics(rgb/255,target/255),"corrected":metrics(pred/255,target/255)}
    return out

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("source",type=Path)
    p.add_argument("--look",default="CCD Classic")
    p.add_argument("--out",type=Path,required=True)
    a=p.parse_args()
    if hashlib.sha256(a.source.read_bytes()).hexdigest()!=SOURCE:
        p.error("Use pinned Darkroom 1.6.0 source")
    with zipfile.ZipFile(a.source) as z:
        looks=dict(load_looks(z))
    cube=looks[a.look]
    t=fit(cube,20261227)
    blob=pack(t)
    assert np.array_equal(unpack(blob),t)
    a.out.mkdir(parents=True,exist_ok=True)
    (a.out/"residual.bin").write_bytes(blob)
    report={"status":"camera-stage model; not hardware verified","look":a.look,
      "input":"post-tone RGB8; sRGB reference, AdobeRGB uncalibrated",
      "table_bytes":len(blob),"sha256":hashlib.sha256(blob).hexdigest(),
      "node_min":t.min(0).tolist(),"node_max":t.max(0).tolist(),
      "at_limit":np.sum((t==MIN)|(t==MAX),axis=0).tolist(),"holdout":evaluate(cube,t)}
    (a.out/"report.json").write_text(json.dumps(report,indent=2)+"\n")
    print(json.dumps(report,indent=2))

if __name__=="__main__":
    main()
