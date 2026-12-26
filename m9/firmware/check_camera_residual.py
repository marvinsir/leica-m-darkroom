#!/usr/bin/env python3
"""Cross-check the integer model against the pinned upstream lookfix models."""
import ast
import hashlib
import sys
from pathlib import Path

import numpy as np
from fit_camera_residual import (COUNT, SHAPE, YCC, BACK, correction,
                                  tetra, unpack, pack, ycc_planes)

def upstream_models(path):
    source=path.read_bytes()
    assert hashlib.sha256(source).hexdigest()=="f73511373407e48b0d00c504fc90c6bd7d2e01774a70b94ee94502ecbaebaee9", "upstream lookfix.py digest mismatch"
    # Only execute the four pure arithmetic functions from the pinned MIT
    # upstream source, not its firmware-building imports or other top-level code.
    allowed={"model_lookup","model_delta","model_thumb","model_jpeg"}
    tree=ast.parse(source,filename=str(path))
    nodes=[n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name in allowed]
    assert {n.name for n in nodes}==allowed
    mod=ast.Module(body=nodes,type_ignores=[])
    ns={"np":np,"CLO":32,"NY":9,"NC":13,"SY":4*13*13,"SB":4*13,"SR":4,
        "THY":tuple(YCC[0]),"THB":tuple(YCC[1]),"THR":tuple(YCC[2]),"BACK":tuple(map(tuple,BACK))}
    exec(compile(mod,str(path),"exec"),ns)
    return ns

def jpeg_model(Y,Cb,Cr,table):
    y8=Y.astype(np.int64).reshape(Y.shape[0]//2,2,Y.shape[1]//4,4).sum((1,3))+4
    c4=np.stack([v.astype(np.int64).reshape(v.shape[0]//2,2,v.shape[1]//2,2).sum((1,3))+2 for v in (Cb,Cr)],axis=-1)
    node,w=tetra(y8.ravel(),c4.reshape(-1,2))
    d=((table[node]*w[...,None]).sum(axis=1)+8)>>4
    d=d.reshape(*y8.shape,3)
    return tuple(np.clip(p.astype(np.int64)+d[...,i].repeat(2,axis=0).repeat(k,axis=1),0,255).astype(np.uint8)
                 for i,(p,k) in enumerate(zip((Y,Cb,Cr),(4,2,2))))

def main():
    a=Path(sys.argv[1]); b=Path(sys.argv[2]).read_bytes()
    models=upstream_models(a);table=unpack(b)
    assert pack(table)==b
    r=np.random.default_rng(123241)
    rgb=np.vstack([r.integers(0,256,(100000,3)),np.repeat(np.arange(256)[:,None],3,1)]).astype(np.uint8)
    mine=correction(rgb.astype(np.int64),table)
    ref=models["model_thumb"](rgb,b)
    if not np.array_equal(mine,ref):
        raise SystemExit(f"thumbnail model differs at {np.count_nonzero(mine!=ref)} channels")
    Y=r.integers(0,256,(480,640),dtype=np.uint8)
    Cb=r.integers(0,256,(480,320),dtype=np.uint8)
    Cr=r.integers(0,256,(480,320),dtype=np.uint8)
    for m,n in zip(jpeg_model(Y,Cb,Cr,table),models["model_jpeg"](Y,Cb,Cr,b)):
        assert np.array_equal(m,n),"JPEG MCU model differs"
    print("PASS: 100256 RGB preview samples and 307200 luma / 307200 chroma JPEG samples exact")
    print("upstream lookfix.py SHA-256:",hashlib.sha256(a.read_bytes()).hexdigest())

if __name__=="__main__":
    main()
