#!/usr/bin/env python3
"""Offline .cube -> camera residual M9L1 research converter (RGB sRGB input).
Neither original full LUT nor firmware code is stored in M9L.
"""
import argparse
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from fit_camera_residual import fit,pack as pack_nodes,evaluate
from m9l import pack, unpack

MAX_INPUT=32*1024*1024
def read_cube(path):
    with Path(path).open("rb") as f:
        b=f.read(MAX_INPUT+1)
    if len(b)>MAX_INPUT:
        raise ValueError("cube too large")
    n=None; rows=[]; seen=set()
    for line in b.decode("utf-8-sig").splitlines():
        line=line.partition("#")[0].strip()
        if not line:continue
        fields=line.split(); key=fields[0]
        if key in ("TITLE","LUT_3D_SIZE","DOMAIN_MIN","DOMAIN_MAX"):
            if rows or key in seen:
                raise ValueError("duplicate or late header")
            seen.add(key)
            if key=="TITLE":
                continue
            if key=="LUT_3D_SIZE":
                if len(fields)!=2:raise ValueError("bad size")
                n=int(fields[1])
                if not 2<=n<=65:raise ValueError("only 2..65 cube grid supported")
            else:
                if len(fields)!=4 or [float(x) for x in fields[1:]]!=([0.0]*3 if key=="DOMAIN_MIN" else [1.0]*3):
                    raise ValueError("only normalized domain 0..1 supported")
            continue
        if n is None or len(fields)!=3 or len(rows)>=n**3:
            raise ValueError("expected normalized 3D-only cube")
        v=[float(x) for x in fields]
        if not all(np.isfinite(x) and 0<=x<=1 for x in v):
            raise ValueError("out-of-range or nonfinite output; no silent clipping")
        rows.append(v)
    if n is None or len(rows)!=n**3:
        raise ValueError("truncated cube")
    # .cube convention R fastest, then G, then B; sampler uses [B,G,R].
    return np.array(rows,dtype=np.float64).reshape(n,n,n,3)

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("source",type=Path)
    ap.add_argument("--name",required=True,help="1..31 ASCII name")
    ap.add_argument("--out",required=True,type=Path)
    ap.add_argument("--allow-research-only",action="store_true",
            help="permit poor approximation, explicitly marked in JSON; not for camera use")
    a=ap.parse_args()
    if a.out.suffix.upper()!=".M9L" or a.out.resolve()==a.source.resolve():
        ap.error("use a distinct .M9L destination")
    cube=read_cube(a.source)
    table=fit(cube,20261227)
    blob=pack(a.name,pack_nodes(table))
    assert unpack(blob)[0]==a.name
    q=evaluate(cube,table)
    u=q["uniform_RGB8"]["corrected"]
    good=u["mean_channel"]<=2 and u["p95_channel"]<=5
    report={"status":"host research only; no released camera loader",
        "name":a.name,"quality_gate":"PASS" if good else "RESEARCH_ONLY",
        "source_grid":cube.shape[0],"holdout":q,
        "gate":"synthetic uniform MAE <=2 and P95 <=5; not camera validation"}
    if not good and not a.allow_research_only:
        print(json.dumps(report,indent=2))
        raise SystemExit("LUT not represented accurately enough by this format; no file written")
    a.out.parent.mkdir(parents=True,exist_ok=True)
    a.out.write_bytes(blob)
    a.out.with_suffix(".json").write_text(json.dumps(report,indent=2)+"\n")
    print(json.dumps(report,indent=2))
if __name__=="__main__":
    main()
