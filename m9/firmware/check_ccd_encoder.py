#!/usr/bin/env python3
"""Actual BF547 JPEG-encoder harness, using upstream pinned simulator.

The image processor is substituted with synthetic YCbCr input (as upstream
jpegencodetest does); this test does not emulate the physical CCD or BF561.
"""
import struct
import sys
from pathlib import Path
import numpy as np
from fit_camera_residual import unpack
from check_camera_residual import jpeg_model

def main():
    tools,old,new,table=map(Path,sys.argv[1:])
    sys.path.insert(0,str(tools.resolve()))
    import m9fw as m
    import jpegencodetest as je
    def parts(p):
        f=m.Firmware.load(str(p))
        return m.find(f.tree,"BF547").data,m.find(f.tree,"LUTS/PROCESS/LUTS").data
    def setup(luts,contrast,saturation,cs):
        h1=struct.unpack_from("<I",luts,4)[0]
        rec=je.INFO-0x360
        laddr,obj=0x1850000,0x1900000
        return [(0x372f4,bytes.fromhex("00601000")),
                (rec+0x136,struct.pack("<bb",contrast,saturation)),
                (rec+0x13a,bytes([cs])),(laddr,luts),
                (0xe2fb8,struct.pack("<I",obj)),(obj+0x5d7d,b"\1"),
                (obj+0x5f2c,b"".join(struct.pack("<I",laddr+h1+2048*i) for i in range(20)))]
    a,al=parts(old);b,bl=parts(new)
    data=table.read_bytes()
    assert bl[0x878c0:0x878c0+len(data)]==data
    a_set,b_set=je.fm_set(a),je.fm_set(b)
    rng=np.random.default_rng(27)
    h,w=240,320
    # Use a colour for each 4x2 block with low within-block noise.
    def pixels(k):
        x=rng.integers(0,256,(h//2,w//4)).repeat(2,0).repeat(k,1)
        return np.clip(x+rng.integers(-12,13,x.shape),0,255).astype(np.uint8)
    P=pixels(4),pixels(2),pixels(2)
    off0,_=je.encode(a,a_set,*P,extra=setup(al,2,2,0))
    off1,_=je.encode(b,b_set,*P,extra=setup(bl,2,2,0))
    assert off0==off1,"Disabled changed"
    print("PASS Disabled: same JPEG bytes as candidate 0.1",flush=True)
    wanted=jpeg_model(*P,unpack(data))
    for cs in (0,1):
        actual,_=je.encode(b,b_set,*P,look=0,extra=setup(bl,68-5*cs,17,cs))
        expected,_=je.encode(b,b_set,*wanted,look=0,extra=setup(bl,2,2,cs))
        assert actual==expected,f"CCD correction differs from model in colour space {cs}"
        assert actual!=off1,"correction did not execute"
        print(f"PASS CCD slot 5, cs={cs}: same JPEG bytes as model",flush=True)
    # Check another active look's effect is unaffected. Upstream 800T
    # receives a synthetic empty halo state, as the original lookfix test.
    old800,_=je.encode(a,a_set,*P,look=0,extra=setup(al,62,14,0))
    new800,_=je.encode(b,b_set,*P,look=0,extra=setup(bl,62,14,0))
    assert old800==new800,"800T changed"
    print("PASS 800T: same JPEG bytes as candidate 0.1",flush=True)

if __name__=="__main__":
    main()
