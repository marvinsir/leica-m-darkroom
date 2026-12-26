#!/usr/bin/env python3
"""Input ordering and identity converter sanity check."""
import tempfile
from itertools import product
from pathlib import Path
import numpy as np
from convert_cube import read_cube,fit,pack_nodes
from m9l import pack,unpack

with tempfile.TemporaryDirectory() as d:
    p=Path(d)/"id.cube"
    p.write_text('TITLE "Identity"\nLUT_3D_SIZE 2\n'+"\n".join(f"{r} {g} {b}" for b,g,r in product([0,1],repeat=3))+"\n")
    a=read_cube(p)
    assert a[0,0,1].tolist()==[1,0,0]
    t=fit(a,20261227);assert np.max(np.abs(t))==0
    assert unpack(pack("Identity",pack_nodes(t)))[0]=="Identity"
    for txt in ["LUT_1D_SIZE 2\n0 0 0\n1 1 1","LUT_3D_SIZE 66","LUT_3D_SIZE 2\n0 0 NaN","LUT_3D_SIZE 2\n0 0 2"]:
        p.write_text(txt)
        try:read_cube(p)
        except ValueError:pass
        else:raise AssertionError(txt)
print("PASS: cube identity, ordering, unsupported header and range checks")
