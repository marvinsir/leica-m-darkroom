"""Marvin 0.5 UI-only hardware candidate. Inputs are local. Never writes to a camera."""
import sys, json, zipfile, argparse
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"firmware"))
import build_candidate as first
import build_about as logo
from build_ccd_candidate import checked, require, leaves, sha, LUTS, BF_SHA, LUTS_SHA, BASE, within
NAME="M9-3_005.UPD"

def build(m,base,source,out,stock=None,translated=None):
    require(sha(base)==first.BASE_SHA,'wrong upstream')
    fw=m.Firmware(base)
    require(fw.pack()==base and len(base)==9554192,"base roundtrip")
    old=leaves(fw,m)
    require(sha(old['BF547'])==BF_SHA and sha(old[LUTS])==LUTS_SHA,'wrong image tables')
    require(old['BF547'][0x6d3a4-BASE:0x6d3a9-BASE]==b'5207\0' and b'800T\0' in old['BF547'],'labels')
    checked(source,first.DARKROOM_SHA)
    with zipfile.ZipFile(source) as z:
        xml=z.read(logo.ICON)
        ttf=z.read(first.FONT_ASSET)
    fonts={}
    counts={}
    for index in (1,2):
        key='GUI/FONT'+str(index)
        fonts[index],chars=first.font_patch(old[key],ttf,key)
        counts[key]=''.join(chars)
    if translated:
        localized=m.Firmware(checked(translated,'fe88f57c8f6a2089579617d8fbb64dcd98a0d871aeb3735ba1eee4a724030fb7'))
        original=old
        old=leaves(localized,m)
        require(old=={**original,'GUI/FONT1':fonts[1],'GUI/FONT2':fonts[2],'GUI/TRANS':old['GUI/TRANS']},'localization changes')
        fw=localized
    fonts[1],ranges=logo.patch_font(fonts[1],xml)
    host=logo.page(old['BF547'],{3:fonts[1],2:fonts[2]})
    require(host.count(b'Unofficial 0.3\0')==1,'page version')
    host=host.replace(b'Unofficial 0.3\0',b'Unofficial 0.5\0')
    within(old['BF547'],host,[(0x3a64c-BASE,0x3a6b6-BASE),(0xd3f4c-BASE,0xd3fcc-BASE)],'About')
    patch={'BF547':host,'GUI/FONT1':fonts[1],'GUI/FONT2':fonts[2]}
    for key,data in patch.items():
        require(len(data)==len(old[key]),key)
        m.find(fw.tree,key).data=data
    data=fw.pack()
    back=m.Firmware(data)
    new=leaves(back,m)
    require(len(data)==(9555428 if translated else len(base)) and back.pack()==data and m.crc32_raw(data)==0,'output')
    require(new=={**old,**patch} and new['GUI/TRANS']==old['GUI/TRANS'],'unexpected change')
    lines,errors=m.check_limits(back)
    errors+=m.check_protected(old,new)+m.check_l1_targets(old,new)
    if stock: errors+=m.check_protected(leaves(m.Firmware(checked(stock,first.STOCK_SHA)),m),new)
    require(not errors,str(errors))
    used=len(m.build_wad(m.find(back.tree,'LUTS/PROCESS').children))
    require(used==4193892 and m.LUTS_ARCHIVE_MAX-used==412,'PROCESS')
    report=dict(file=NAME,sha256=sha(data),bytes=len(data),base_sha256=sha(base),limits=lines,
                changed=sorted(k for k in new if new[k]!=(original if translated else old)[k]),glyphs=counts,logo_ranges=ranges,
                tran_sha256=sha(new['GUI/TRANS']),lut_sha256=sha(new[LUTS]),physical_test=False)
    print(json.dumps(report),flush=True)
    out.mkdir(exist_ok=True,parents=True)
    (out/NAME).write_bytes(data)
    (out/'report.json').write_text(json.dumps(report,indent=2)+'\n')

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for k in ['base','stock','source','tools','out']:p.add_argument('--'+k,type=Path,required=True)
    p.add_argument('--translated',type=Path)
    a=p.parse_args()
    sys.path.insert(0,str(a.tools.resolve()))
    import m9fw
    build(m9fw,checked(a.base,first.BASE_SHA),a.source,a.out,stock=a.stock,translated=a.translated)
