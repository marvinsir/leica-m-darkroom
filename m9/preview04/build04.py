"""M Private Darkroom 0.4 preview 1. One look chosen offline, no runtime loader.
Uses LiJianle's pinned m9fw.py and deadcode.py, retaining their MIT notice.
"""
import argparse, hashlib, json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent
sys.path.append(str(ROOT.parent/'firmware/sd'))
import m9l

BASE = '153b7a12f93432c33811f27e11b93046b1aa1d905bed64116ddeb377ceac068b'
LEGACY = 'fe88f57c8f6a2089579617d8fbb64dcd98a0d871aeb3735ba1eee4a724030fb7'
LUT = 'LUTS/PROCESS/LUTS'
POS = 0x878c0
def sha(b):
    return hashlib.sha256(b).hexdigest()

def check(ok,message):
    if not ok:
        raise ValueError(message)

def read(p,size):
    with p.open('rb') as f:
        data=f.read(size+1)
    check(len(data)==size, 'Unexpected input size')
    return data

def build(base,profile=None,legacy=None):
    import m9fw as m
    check(bool(profile)!=bool(legacy),'Choose one source')
    raw=read(base,9555428)
    check(sha(raw)==BASE,'Requires exact 0.3')
    fw=m.Firmware(raw)
    def sections(f):return {k:v.data for k,v in m.walk(f.tree) if not v.is_dir}
    before=sections(fw)
    h=bytearray(before['BF547'])
    l=bytearray(before[LUT])
    label=0x6d3a4-0x20000
    check(h[label:label+5]==b'CCD\0\0','Wrong slot')
    start=h.index(b'Unofficial 0.3\0',0x1a64c,0x1a6b6)
    h[start:start+14]=b'Unofficial 0.4'
    catalog=json.loads((ROOT/'looks.json').read_text('utf-8'))
    if legacy:
        original=read(legacy,9555428)
        check(sha(original)==LEGACY,'Requires exact 0.1 for 5207')
        src=sections(m.Firmware(original))
        for offset,n in [(0x648c0+68*2048,4096),(0xb44+17*36,36),(0xb44+22*36,36),(POS,6084)]:
            l[offset:offset+n]=src[LUT][offset:offset+n]
        for offset in (0x4d3f4,0x4d44e):
            h[offset:offset+18]=src['BF547'][offset:offset+18]
        code='5207'
        check(l==src[LUT],'Legacy tables not restored')
    else:
        blob=read(profile,m9l.FILE_BYTES)
        title,payload=m9l.unpack(blob)
        rec=catalog.get(title)
        check(rec and rec['digest']==sha(blob),'Unknown or research-only profile')
        code=rec['code']
        l[POS:POS+6084]=payload
    h[label:label+5]=code.encode('ascii').ljust(5,b'\0')
    m.find(fw.tree,'BF547').data=bytes(h)
    m.find(fw.tree,LUT).data=bytes(l)
    result=fw.pack()
    new=m.Firmware(result)
    after=sections(new)
    check(len(result)==len(raw) and m.crc32_raw(result)==0 and new.pack()==result,'Container')
    check(after=={**before,'BF547':bytes(h),LUT:bytes(l)},'Unexpected section')
    check(not m.check_l1_targets(before,after) and not m.check_limits(new)[1],'Platform limits')
    used=len(m.build_wad(m.find(new.tree,'LUTS/PROCESS').children))
    check(used==4193892 and m.LUTS_ARCHIVE_MAX-used==412,'PROCESS')
    return code,result

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--base',type=Path,required=True)
    p.add_argument('--tools',type=Path,default=ROOT/'tools')
    g=p.add_mutually_exclusive_group(required=True)
    g.add_argument('--look',type=Path)
    g.add_argument('--legacy',type=Path)
    p.add_argument('--out',type=Path,required=True)
    a=p.parse_args()
    sys.path.insert(0,str(a.tools.resolve()))
    code,result=build(a.base,a.look,a.legacy)
    expected=json.loads((ROOT/'builds.json').read_text('utf-8'))
    check(expected[code]==sha(result),'Unexpected build digest')
    a.out.mkdir(parents=True,exist_ok=True)
    dst=a.out/'M9-3_004.UPD'
    with dst.open('xb') as f:f.write(result)
    print(code,sha(result),dst,'Unofficial preview. No physical camera validation.')
if __name__=='__main__':main()
