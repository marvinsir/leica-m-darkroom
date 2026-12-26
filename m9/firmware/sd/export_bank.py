#!/usr/bin/env python3
"""Generate the eight owned Darkroom M9L v1 research files and metrics."""
import argparse
import hashlib
import json
import sys
import zipfile
from pathlib import Path

FW = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(FW))
from fit_camera_residual import fit, pack as pack_nodes, evaluate, load_looks, SOURCE
from m9l import pack, unpack, FILE_BYTES

FILES = {
    "CCD Classic": "CCD.M9L",
    "Forest Chrome": "FOREST.M9L",
    "Amber Negative": "AMBER.M9L",
    "Tokyo Night": "TOKYO.M9L",
    "Silver Gelatin": "SILVER.M9L",
    "Portrait 160": "PORTRAIT.M9L",
    "Cinema 250": "CINEMA.M9L",
    "Tungsten 500": "TUNGSTEN.M9L",
}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("source",type=Path)
    p.add_argument("--out",type=Path,required=True)
    a=p.parse_args()
    if hashlib.sha256(a.source.read_bytes()).hexdigest()!=SOURCE:
        p.error("Use pinned Darkroom 1.6.0 source")
    with zipfile.ZipFile(a.source) as z:
        looks=dict(load_looks(z))
    assert set(looks)==set(FILES)
    a.out.mkdir(parents=True,exist_ok=True)
    out=[]
    for name,filename in FILES.items():
        table=fit(looks[name],20261227)
        payload=pack_nodes(table)
        # CCD Classic must match the published candidate, byte for byte.
        if name=="CCD Classic":
            assert payload==(FW/"ccd-classic-residual.bin").read_bytes()
        data=pack(name,payload)
        assert unpack(data)==(name,payload)
        (a.out/filename).write_bytes(data)
        q=evaluate(looks[name],table)
        uniform=q["uniform_RGB8"]["corrected"]
        usable=uniform["mean_channel"]<=2 and uniform["p95_channel"]<=5
        out.append({"quality_gate":"PASS" if usable else "RESEARCH_ONLY",
            "name":name,"file":filename,"bytes":FILE_BYTES,
            "sha256":hashlib.sha256(data).hexdigest(),"residual_sha256":hashlib.sha256(payload).hexdigest(),
            "holdout":q})
        print(name, q["uniform_RGB8"]["corrected"],flush=True)
    (a.out/"manifest.json").write_text(json.dumps({
        "format":"M9L1","status":"host research only; no released firmware loader",
        "profile":"fixed neutral matrices and tones, as candidate 0.2 slot 5; sRGB LUT; AdobeRGB uncalibrated",
        "source_sha256":SOURCE,"looks":out},indent=2)+"\n")

if __name__=="__main__":
    main()
