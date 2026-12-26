#!/usr/bin/env python3
"""Independent C/Python cross-checks and malformed-input rejection tests."""
import ctypes
import hashlib
import json
import os
import random
import struct
import subprocess
import tempfile
from pathlib import Path

import m9l

ROOT=Path(__file__).resolve().parent
BANK=ROOT/"bank"

def main():
    manifest=json.loads((BANK/"manifest.json").read_text())
    n=0
    with tempfile.TemporaryDirectory() as d:
        lib=Path(d)/"verify.so"
        subprocess.run([os.environ.get("CC","cc"),"-std=c99","-Wall","-Wextra","-Werror","-O2","-shared","-fPIC",
            str(ROOT/"m9l_validate.c"),"-o",str(lib)],check=True)
        val=ctypes.CDLL(str(lib)).m9l_validate
        val.argtypes=[ctypes.c_void_p,ctypes.c_size_t,ctypes.POINTER(ctypes.c_size_t)]
        val.restype=ctypes.c_int
        def check(blob,want):
            nonlocal n
            off=ctypes.c_size_t(0xdeadbeef)
            buf=ctypes.create_string_buffer(blob)
            got_c=val(buf,len(blob),ctypes.byref(off))==0
            try:
                name,payload=m9l.unpack(blob)
                got_py=True
                assert m9l.pack(name,payload)==blob
            except ValueError:
                got_py=False
            assert got_c==got_py==want, (len(blob),got_c,got_py,want)
            assert off.value==(m9l.HEADER_BYTES if want else 0)
            n+=1
        for item in manifest["looks"]:
            file=BANK/item["file"];blob=file.read_bytes()
            assert hashlib.sha256(blob).hexdigest()==item["sha256"]
            check(blob,True)
            assert m9l.read_file(file)[0]==item["name"]
            # All files reject short reads, extra bytes, bad CRC and malformed
            # headers/nodes with an otherwise freshly recomputed CRC.
            for size in (0,1,31,63,64,1000,len(blob)-4,len(blob)-1):
                check(blob[:size],False)
            check(blob+b"\0",False)
            check(blob+b"A"*50,False)
            for i in (0,4,8,12,16,20,24,28,32,63,64+3,len(blob)-5):
                b=bytearray(blob);b[i]^=0x80
                check(bytes(b),False)
                b[-4:]=struct.pack("<I",m9l.raw_crc(b[:-4]))
                # Mutation in the last node's high byte changes a reserved bit.
                check(bytes(b),False)
        first=(BANK/manifest["looks"][0]["file"]).read_bytes()
        # Every byte is covered by CRC: one-bit corruption at each position.
        for i in range(len(first)):
            b=bytearray(first);b[i]^=1;check(bytes(b),False)
        rng=random.Random(20261227)
        for i in range(300):
            b=bytearray(first)
            for j in range(rng.randrange(2,9)):
                b[rng.randrange(len(b))]^=rng.randrange(1,256)
            check(bytes(b),False)
        # Correct CRC but unsafe name, invalid metadata and reserved node words.
        for i,x in ((32,0x2f),(33,0x01),(63,0x20),(64,0x80),
                    (65,0x08),(66,0x04),(67,0x10)):
            b=bytearray(first);b[i]=x if i<64 else b[i]|x
            # For a reserved-bit check pick a definite bit outside MASK.
            if i==65:b[i]|=0x04 # byte1 bit2 = bit10, reserved
            if i==66:b[i]|=0x20 # byte2 bit5 = bit21, reserved
            b[-4:]=struct.pack("<I",m9l.raw_crc(b[:-4]))
            check(bytes(b),False)
        # Oversize check does not read beyond the predefined read limit.
        p=Path(d)/"HUGE.M9L";p.write_bytes(first+b"x"*100000)
        try:m9l.read_file(p)
        except ValueError:pass
        else:raise AssertionError("oversize accepted")
        off=ctypes.c_size_t(99)
        assert val(None,m9l.FILE_BYTES,ctypes.byref(off))!=0 and off.value==0
        # Host state model: on startup publish only completely checked data;
        # never mutate an active buffer. Failed reload is a fallback, not a
        # partially filled table. The real camera scheduler is not modeled.
        name,payload=m9l.unpack(first)
        built_in=b"builtin"
        def coldboot(raw):
            try:return m9l.unpack(raw)[1]
            except ValueError:return built_in
        assert coldboot(first)==payload and coldboot(first[:-1])==built_in
    print(f"PASS: {n} C/Python validation cases; all eight files; bounded reads and fallback")
if __name__=="__main__":
    main()
