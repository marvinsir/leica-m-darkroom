"""About-only 0.3 research candidate. Read the original Android icon from the pinned archive."""
import argparse
import io
import json
from pathlib import Path
import re
import struct
import sys
import xml.etree.ElementTree as ET
import zipfile

from build_candidate import DARKROOM_SHA, glyph, metadata, visible, widths
from build_ccd_candidate import BASE, checked, leaves, require, sha, within

INPUT = "4aa02493dd4550f95f1efd594f639d2d3ecab8e170092b11f347657cec341599"
NAME = "M9-3_003.UPD"
ICON = "app/res/drawable/darkroom_icon.xml"
ATTR = "{http://schemas.android.com/apk/res/android}"
PAPER, RED, DIM = "F4F0E7", "DB3845", "B4AEA3"
LOGO = 44

def polygon(path):
    # Only the absolute M/L/H/V/Z subset in Marvin's Android vector.
    t = re.findall(r'[MLHVZ]|[0-9.]+', path)
    require(''.join(t) == path.replace(',', '') and t[-1]=='Z', 'unsupported icon path')
    pts = []
    it = iter(t)
    for op in it:
        if op in ('M','L'):
            x, y = float(next(it)), float(next(it))
        elif op == 'V':
            y = float(next(it))
        elif op == 'H':
            x = float(next(it))
        elif op == 'Z':
            break
        else:
            raise ValueError('unknown path command')
        pts.append((x,y))
    return pts

def compile_icon(xml):
    # Compile two independent 4-bit coverage glyphs, keeping the red underline.
    import numpy as np
    tree = ET.fromstring(xml)
    axis = 22 + (np.arange(LOGO*4)+0.5)*64/(LOGO*4)
    x,y = np.meshgrid(axis,axis)
    layers = {color:np.zeros(x.shape,dtype=bool) for color in (PAPER,RED)}
    for node in tree.findall('path'):
        pts = polygon(node.get(ATTR+'pathData'))
        mask = np.zeros(x.shape,dtype=bool)
        for (a,b),(c,d) in zip(pts,pts[1:]+pts[:1]):
            if b != d:
                mask ^= ((b>y)!=(d>y)) & (x < (c-a)*(y-b)/(d-b)+a)
        layers[node.get(ATTR+'fillColor')[1:]] |= mask
    require(not (layers[PAPER]&layers[RED]).any(),'overlapping icon colours')
    for mask in layers.values():
        pix = mask.reshape(LOGO,4,LOGO,4).sum((1,3)).astype('uint8')
        v,u = np.nonzero(pix)
        x0,y0 = int(u.min()),int(v.min())
        block = pix[y0:v.max()+1,x0:u.max()+1]
        yield struct.pack('<bbBB',x0,y0,block.shape[1],block.shape[0])+block.tobytes()

def patch_font(src, xml):
    _,_,count,tab = metadata(src)
    used = bytearray(tab)
    used[:16] = bytes([1])*16
    for cp in range(count):
        e,_,aa,mono = glyph(src,cp)
        ranges = [(mono,((src[e+2]+7)//8)*src[e+3])]
        if aa:
            ranges.append((aa,4+src[aa+2]*src[aa+3]))
        for off,n in ranges:
            require(off+n<=tab or n==0,'bitmap bounds')
            if n: used[off:off+n]=bytes([1])*n
    data = bytearray(src)
    allowed = []
    for cp,buf in enumerate(compile_icon(xml),0xe000):
        e,_,aa,mono = glyph(src,cp)
        require(not aa and not mono and max(src[e+2:e+4])<=1,'code point used')
        start = used.find(bytes(len(buf)))
        require(start>=16,'no free bitmap storage')
        end = start+len(buf)
        used[start:end]=bytes([1])*len(buf)
        data[start:end]=buf
        data[e+2:e+8]=bytes([1,1,LOGO])+start.to_bytes(3,'little')
        allowed.extend([(start,end),(e+2,e+8)])
    within(src,data,allowed,'FONT1')
    return bytes(data),allowed

def page(host,fonts):
    start,stop,table = 0x3a64c-BASE,0x3a6b6-BASE,0xd3f4c-BASE
    require(host[start:stop].endswith(b'github.com/LiJianle/leica-m9\0'),'wrong About pool')
    rows=[
        ('About',PAPER,10,5,3),
        (None,'8E8E94',-10,5,3),
        ('\ue000',PAPER,18,49,3),
        ('\ue001',RED,18,49,3),
        ('M Private Darkroom',PAPER,78,44,2),
        ('Unofficial 0.3',DIM,78,73,3),
        ('© 2026 Marvin (marvinsir)',PAPER,16,119,3),
        ('github.com/marvinsir',PAPER,16,176,3)]
    pool,records=bytearray(),bytearray()
    for text,color,x,y,font in rows:
        if text is None:
            ptr=0xc0ac2
            require(host[ptr-BASE:].startswith(b'MENU: back\0'),'wrong back label')
        else:
            ptr=BASE+start+len(pool)
            pool.extend(text.encode('utf8')+b'\0')
            f=fonts[font]
            require(all(visible(f,ch) for ch in text),'missing glyph '+text)
            require(x+widths(f,text)[0]<=308,'line too wide '+text)
        records.extend(struct.pack('<I4shhI',ptr,b'\0'+bytes.fromhex(color),x,y,font))
    require(len(pool)<=stop-start and len(records)==128,'About data overflow')
    out=bytearray(host)
    out[start:stop]=pool.ljust(stop-start,b'\0')
    out[table:table+128]=records
    within(host,out,[(start,stop),(table,table+128)],'About')
    return bytes(out)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for key in ('tools','base','darkroom','out'):
        p.add_argument('--'+key,required=True,type=Path)
    a=p.parse_args()
    sys.path.insert(0,str(a.tools.resolve()))
    import m9fw as m
    fw=m.Firmware(checked(a.base,INPUT))
    old=leaves(fw,m)
    with zipfile.ZipFile(io.BytesIO(checked(a.darkroom,DARKROOM_SHA))) as z:
        xml=z.read(ICON)
        require('© 2026 Marvin (marvinsir)' in z.read('app/res/values/strings.xml').decode(),'rights mismatch')
    font,spans=patch_font(old['GUI/FONT1'],xml)
    h=page(old['BF547'],{3:font,2:old['GUI/FONT2']})
    m.find(fw.tree,'GUI/FONT1').data=font
    m.find(fw.tree,'BF547').data=h
    out=fw.pack()
    back=m.Firmware(out)
    new=leaves(back,m)
    require(len(out)==len(fw.enc) and back.pack()==out and m.crc32_raw(out)==0,'container')
    require(new==dict(old,**{'GUI/FONT1':font,'BF547':h}),'unexpected section')
    lines,errors=m.check_limits(back)
    errors+=m.check_l1_targets(old,new)
    require(not errors,str(errors))
    used=len(m.build_wad(m.find(back.tree,'LUTS/PROCESS').children))
    require(used==4193892 and m.LUTS_ARCHIVE_MAX-used==412,'PROCESS changed')
    report=dict(filename=NAME,sha256=sha(out),bytes=len(out),input_sha256=INPUT,
                icon_sha256=sha(xml),font1_ranges=spans,process_margin=412,limits=lines,
                changed=['GUI/FONT1 logo glyphs','BF547 About strings and row data'],
                status='About-only test. No SD loader installed. No hardware verification.')
    a.out.mkdir(parents=True,exist_ok=True)
    (a.out/NAME).write_bytes(out)
    (a.out/'report.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report))
if __name__=='__main__':main()
