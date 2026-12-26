#!/usr/bin/env python3
"""Build a strictly scoped experimental CCD Classic JPEG-look firmware.
Input is the exact GUI-only candidate 0.1. Reuses existing live slot 5
(5207), without adding code, slot, storage or buffers. BF547 data only
(label and preview mean matrices); no new processor instructions.
"""
import argparse
import hashlib
import json
import struct
import sys
from pathlib import Path

BASE_SHA="fe88f57c8f6a2089579617d8fbb64dcd98a0d871aeb3735ba1eee4a724030fb7"
STOCK_SHA="c3d30d7124abe6a3674cf2095719c178454b8773b1454cb70cf54ae468024da4"
RESIDUAL_SHA="0e6e0d0c777227cb0d853cabd566804b40f8c236c56ef86d7711d389fbe13192"
BF_SHA="9e7eec98340a9b4ebd609de4b38c440392f263a7f14542169e182fc34cd49510"
LUTS_SHA="e6db9a4df03bd3632584541c78e324c86178de69d12536530d3c4de834bd46b3"
NAME="M9-3_002.UPD"
LUTS="LUTS/PROCESS/LUTS"
TONE, MAT, RES = 0x648c0,0xb44,0x878c0
BASE=0x20000
SLOT=5

def sha(b):return hashlib.sha256(b).hexdigest()
def require(test,msg):
    if not test:raise ValueError(msg)
def checked(path,exp):
    b=path.read_bytes();require(sha(b)==exp,"digest mismatch "+str(path));return b
def leaves(fw,m):return {k:n.data for k,n in m.walk(fw.tree) if not n.is_dir}
def pack_mean(pair):
    p=struct.unpack("<18h",pair)
    return struct.pack("<9h",*((a+b)//2 for a,b in zip(p[:9],p[9:])))
def within(before,after,regions,label):
    require(len(before)==len(after),label+": length changed")
    for i,(a,b) in enumerate(zip(before,after)):
        if a!=b:require(any(s<=i<e for s,e in regions),f"{label}: outside allowlist {i:#x}")
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--tools",type=Path,required=True,help="pinned upstream tools directory")
    p.add_argument("--base",type=Path,required=True)
    p.add_argument("--residual",type=Path,required=True)
    p.add_argument("--stock",type=Path,help="official 1.216 for additional protected data comparison")
    p.add_argument("--out",type=Path,required=True)
    a=p.parse_args()
    sys.path.insert(0,str(a.tools.resolve()))
    import m9fw as m
    base=m.Firmware(checked(a.base,BASE_SHA))
    require(base.pack()==base.enc,"input round trip")
    old=leaves(base,m)
    size=lambda x:len(m.build_wad(x.children)) if x.is_dir else len(x.data)
    original_partition_sizes={s:size(m.find(base.tree,s)) for s in m.FLASH_PARTITIONS}
    require(sha(old["BF547"])==BF_SHA and sha(old[LUTS])==LUTS_SHA,"input section digests")
    l=bytearray(old[LUTS]); bf=bytearray(old["BF547"])
    require(struct.unpack_from("<II",l,4)==(TONE,MAT),"unexpected LUT header")
    require(struct.unpack_from("<I",l,0x30)[0]==0x1000,"unexpected weight pointer")
    require(struct.unpack_from("<5I",bf,0x4a940-BASE)==(0x5000,0x66f4,0x7de8,0x94dc,RES),"unexpected correction pointer table")
    require(struct.unpack_from("<5I",bf,0x6d32c-BASE)==(0x6d3a4,SLOT,0,0x100,0),"unexpected active film slot")
    require(bytes(bf[0x6d3a4-BASE:0x6d3a4-BASE+5])==b"5207\0","unexpected slot name")
    residual=checked(a.residual,RESIDUAL_SHA)
    require(len(residual)==6084 and all(not x&~(63<<22|127<<11|127) for (x,) in struct.iter_unpack("<I",residual)),"invalid correction words")
    require(RES==TONE+70*2048 and RES+6084<=len(l),"residual region")
    lr=[];br=[]
    # Active camera slot 5 uses tone tables 68,69 for ISO 160+ and PULL 80.
    # The neutral starting point is the existing standard sRGB table for each
    # of those families. Upstream highlight reconstruction stays enabled for
    # film mode; therefore not a guarantee of identical stock neutral JPEGs.
    for dst,src in [(68,2),(69,12)]:
        d=TONE+2048*dst;s=TONE+2048*src
        t=bytes(l[s:s+2048]);require(len(t)==2048 and all(y>=x for x,y in zip(t,t[1:])),"tone curve")
        l[d:d+2048]=t;lr.append((d,d+2048))
    # Standard saturation matrices 2 (sRGB) and 7 (Adobe RGB) to the
    # existing look-5 matrix locations 17 and 22. Same lengths.
    for dst,src,preview in [(17,2,0x6d3f4),(22,7,0x6d44e)]:
        d=MAT+36*dst;s=MAT+36*src
        oldpair=bytes(l[d:d+36]);newpair=bytes(l[s:s+36])
        v=struct.unpack("<18h",newpair)
        require(all(sum(max(x,0) for x in v[i:i+3])<32768 for i in range(0,18,3)),"matrix positive sum")
        off=preview-BASE
        require(bytes(bf[off:off+18])==pack_mean(oldpair),"unexpected preview matrix")
        bf[off:off+18]=pack_mean(newpair);br.append((off,off+18))
        l[d:d+36]=newpair;lr.append((d,d+36))
    l[RES:RES+6084]=residual;lr.append((RES,RES+6084))
    # Existing string storage is five bytes including NUL. Keep offsets and
    # menu value unchanged; use CCD rather than an overlong name.
    off=0x6d3a4-BASE;bf[off:off+5]=b"CCD\0\0";br.append((off,off+5))
    within(old[LUTS],l,lr,"LUTS")
    within(old["BF547"],bf,br,"BF547")
    require(bytes(l[0x1000:0x5000])==old[LUTS][0x1000:0x5000],"dual-output weight area")
    m.find(base.tree,LUTS).data=bytes(l)
    m.find(base.tree,"BF547").data=bytes(bf)
    out=base.pack();back=m.Firmware(out)
    require(back.pack()==out and m.crc32_raw(out)==0,"firmware round trip")
    require(len(out)==len(base.enc),"UPD grew")
    new=leaves(back,m)
    require({k for k in old if old[k]!=new[k]}=={LUTS,"BF547"},"unexpected changed section")
    require(new[LUTS]==bytes(l) and new["BF547"]==bytes(bf),"changes did not survive")
    tot=len(m.build_wad(m.find(back.tree,"LUTS/PROCESS").children))
    require(tot==4193892 and tot<=m.LUTS_ARCHIVE_MAX,"PROCESS RAM grew or overflowed")
    for section in m.FLASH_PARTITIONS:
        n=m.find(back.tree,section)
        require(size(n)==original_partition_sizes[section],section+" size changed")
    lines,errors=m.check_limits(back)
    errors+=m.check_l1_targets(old,new)
    if a.stock:
        stock=m.Firmware(checked(a.stock,STOCK_SHA))
        errors+=m.check_protected(leaves(stock,m),new)
    require(not errors,"; ".join(errors))
    h,langs=m.parse_trans(m.find(back.tree,"GUI/TRANS").data)
    require(m.build_trans(h,langs)==new["GUI/TRANS"],"translation round trip")
    a.out.mkdir(parents=True,exist_ok=True)
    (a.out/NAME).write_bytes(out)
    (a.out/"SHA256SUMS.txt").write_text(f"{sha(out)}  {NAME}\n")
    report={"status":"experimental candidate, not hardware verified","name":NAME,"sha256":sha(out),
        "size":len(out),"base_sha256":BASE_SHA,"table_sha256":RESIDUAL_SHA,
        "look":"CCD Classic","menu_label":"CCD","replaces_slot":5,"replaces_name":"5207",
        "lut_regions":[[hex(s),hex(e)] for s,e in lr],
        "bf547_data_regions":[[hex(s+BASE),hex(e+BASE)] for s,e in br],
        "changed_sections":[LUTS,"BF547"],"changed_bytes":{k:sum(x!=y for x,y in zip(old[k],new[k])) for k in (LUTS,"BF547")},
        "process_bytes":tot,"process_margin":m.LUTS_ARCHIVE_MAX-tot,
        "stock_protection_checked":bool(a.stock),"crc_zero":True,"roundtrip":True,
        "l1_target_check":True,"memory_limits":lines,
        "limitations":["no camera test","AdobeRGB colour not calibrated","film mode highlight fold remains",
          "host arithmetic matches upstream models, not BF561 or hardware output","full upstream suite pending"]}
    (a.out/"report.json").write_text(json.dumps(report,indent=2)+"\n")
    print(json.dumps(report,indent=2))
if __name__=="__main__":
    main()
