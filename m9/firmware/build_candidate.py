"""Build a first hardware-test candidate from the pinned, published upstream v1.4.
The new work changes the GUI data only, preserving code, layout metrics and imaging tables.
Run with existing, legally obtained camera firmware files. No firmware is stored in git.
"""
from pathlib import Path
import argparse
import hashlib
import io
import json
import struct
import sys
import zipfile

from PIL import Image, ImageDraw, ImageFont
from fontTools.ttLib import TTFont

UPSTREAM_COMMIT = "647619d617c79f3dab7c5895c4c6dabad3b47cac"
BASE_SHA = "66831ecb0c96d197b0b6f9f0be00728f7ce970da5beac6d251aceb3ab68be79e"
STOCK_SHA = "c3d30d7124abe6a3674cf2095719c178454b8773b1454cb70cf54ae468024da4"
DARKROOM_SHA = "85a6bf1ad46f7ad3d5769a17da6fe8cda43bdde30fc5b2d2fb5bc91bf433381b"
NAME = "M9-3_001.UPD"
FONT_ASSET = "app/res/font/f56_regular.otf"
LANG_KEYS = {"zh": "zh-Hant", "zh_s": "zh-Hans", "jp": "ja"}
# Keep labels used by upstream's specialized INFO / DELETE glyph renderers unchanged.
COMPACT = {"Film simulation":"フィルム調", "Image quality":"画質設定",
 "WB shift":"WB補正", "High ISO NR":"高感度NR", "DR optimizer":"DR補正",
 "High quality JPG":"高画質JPG", "Pixel mapping":"画素補正", "Run mapping":"検出開始",
 "Enhanced AWB":"AWB補正", "Film look":"フィルム調", "Grain effect":"粒状感",
 "Date print":"日付印字", "Quick controls":"クイック設定", "Exposure fix":"明るさ補正",
 "Exposure · File":"露出・ファイル", "INFO layout":"INFO設定",
 "Shots left":"撮影可能", "Self-timer mode":"セルフタイマー",
 "SET to save":"SET 保存", "View only":"表示のみ"}

def require(test, message):
    if not test:
        raise ValueError(message)

def sha(data):
    return hashlib.sha256(data).hexdigest()

def checked(path, expected):
    data = path.read_bytes()
    require(sha(data) == expected, f"SHA-256 mismatch for {path.name}: {sha(data)}")
    return data

def metadata(data):
    asc, desc, count, tab, flag = struct.unpack_from("<5I", data, len(data)-20)
    require(flag == 0 and tab + count*12 + 20 == len(data), "Unexpected font format")
    return asc, desc, count, tab

def glyph(data, cp):
    asc, desc, count, tab = metadata(data)
    if cp >= count:
        return None
    e = tab + 12*cp
    return e, data[e+4], int.from_bytes(data[e+5:e+8], "little"), struct.unpack_from("<I",data,e+8)[0]

def visible(data, c):
    if c in " \n":
        return True
    g = glyph(data, ord(c))
    if not g:
        return False
    e, advance, aa, mono = g
    _,_,_,tab=metadata(data)
    if aa:
        return aa+4 <= tab and 0 < data[aa+2]*data[aa+3] <= tab-aa-4
    return 0 < mono < tab and data[e+2] > 0 and data[e+3] > 0

def widths(data, text):
    return [sum(glyph(data,ord(c))[1] if glyph(data,ord(c)) else 0 for c in line)
            for line in text.split("\n")]

def font_patch(data, ttf, label):
    # The upstream AA rasterizer supports per-glyph 0..16 alpha values.
    # Reuse allocated rectangles in-place. The fallback monochrome data, advances,
    # pointers and private-use panel glyphs remain byte-identical.
    asc,desc,count,tab=metadata(data)
    spans=[]
    for cp in range(count):
        e,adv,a,m=glyph(data,cp)
        if a:
            require(a+4 <= tab, f"Bad AA offset U+{cp:04X}")
            w,h=data[a+2:a+4]
            require(a+4+w*h <= tab, f"Bad AA bounds U+{cp:04X}")
            spans.append((a,a+4+w*h,cp,"aa"))
        n=((data[e+2]+7)//8)*data[e+3]
        if m and n:
            require(m+n <= tab, f"Bad bitmap bounds U+{cp:04X}")
            spans.append((m,m+n,cp,"mono"))
    # Interval overlap check for the candidate glyphs only.
    cmap=TTFont(io.BytesIO(ttf)).getBestCmap()
    font=ImageFont.truetype(io.BytesIO(ttf),64)
    out=bytearray(data)
    patched=[]; skipped=[]
    for cp in range(33,127):
        if cp not in cmap or cp>=count:
            continue
        e,adv,a,_=glyph(data,cp)
        if not a:
            skipped.append(chr(cp));continue
        x,y,w,h=struct.unpack_from("<bbBB",data,a)
        if not (0<w<=adv+5 and 0<h<=asc+desc+1 and 0<=y<=asc+desc+1-h):
            skipped.append(chr(cp));continue
        start,end=a,a+4+w*h
        if any(lo<end and hi>start and (k!=cp or kind!="aa") for lo,hi,k,kind in spans):
            skipped.append(chr(cp));continue
        c=chr(cp)
        box=font.getbbox(c)
        if not box or box[2]<=box[0] or box[3]<=box[1]:
            continue
        im=Image.new("L",(box[2]-box[0],box[3]-box[1]))
        ImageDraw.Draw(im).text((-box[0],-box[1]),c,font=font,fill=255)
        bb=im.getbbox()
        if not bb: continue
        im=im.crop(bb)
        scale=min(w/im.width,h/im.height)
        im=im.resize((max(1,min(w,round(im.width*scale))),max(1,min(h,round(im.height*scale)))),Image.Resampling.LANCZOS)
        rect=Image.new("L",(w,h))
        rect.paste(im,((w-im.width)//2,h-im.height))
        payload=bytes((v*16+127)//255 for v in rect.tobytes())
        require(max(payload)>0,"Blank glyph")
        out[a+4:end]=payload
        if data[a+4:end]!=payload:
            patched.append(c)
    require(len(patched)>=20,f"{label}: too few eligible glyphs ({len(patched)})")
    require(len(out)==len(data) and out[tab:]==data[tab:],f"{label}: font metrics changed")
    print(f"{label}: substituted {len(patched)} F5.6 glyphs; unchanged slots/metrics. skipped {''.join(skipped)}")
    return bytes(out),patched

def translations(fw,m9fw, glossary,fonts):
    # Existing languages, text keys, and binary-search order are preserved.
    # Leave longer or missing-glyph strings in the upstream language.
    h,langs=m9fw.parse_trans(m9fw.find(fw.tree,"GUI/TRANS").data)
    edits={}; additions={}; skipped=[]
    for raw,pairs in langs:
        code=m9fw.lang_code(raw)
        if code not in LANG_KEYS:continue
        mapping=dict(pairs)
        for k,values in glossary.items():
            if code=="jp":
                desired=COMPACT.get(k,values["ja"])
                # Preserve already-localized stock terms.
                if k in mapping and mapping[k]!=k:continue
            else:
                # Keep Chinese labels used by the special-rendered quick panel.
                desired={"High quality JPG":("高畫質 JPG" if code=="zh" else "高画质 JPG"),
                         "Free, open source, unofficial":("免費開源・非官方韌體" if code=="zh" else "免费开源・非官方固件")}.get(k)
                if not desired:continue
            current=mapping.get(k,k)
            if current==desired:continue
            if not all(visible(f,c) for f in fonts for c in desired):
                skipped.append([code,k,"missing glyph"]);continue
            # Respect original line count and be conservative on compact labels.
            if len(desired.split("\n"))>len(current.split("\n")):
                skipped.append([code,k,"line count"]);continue
            if any(max(widths(f,desired))>min(290,max(widths(f,current))) for f in fonts):
                skipped.append([code,k,"pixel width"]);continue
            target=edits if k in mapping else additions
            target.setdefault(code,{})[k]=desired
    print("translation edits:",{k:len(v) for k,v in edits.items()},
          "additions:",{k:len(v) for k,v in additions.items()},"skipped:",len(skipped))
    return edits,additions,skipped

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--upstream",type=Path,required=True)
    p.add_argument("--base",type=Path,required=True);p.add_argument("--stock",type=Path,required=True)
    p.add_argument("--darkroom",type=Path,required=True);p.add_argument("--out",type=Path,required=True)
    a=p.parse_args()
    sys.path.insert(0,str(a.upstream.resolve()/"tools"))
    import m9fw
    stock=m9fw.Firmware(checked(a.stock,STOCK_SHA))
    base=m9fw.Firmware(checked(a.base,BASE_SHA))
    checked(a.darkroom,DARKROOM_SHA)
    require(stock.pack()==stock.enc and base.pack()==base.enc,"Input round trip failed")
    def leaves(fw):return {k:n.data for k,n in m9fw.walk(fw.tree) if not n.is_dir}
    before=leaves(base);original=leaves(stock)
    require(before.keys()==original.keys(),"Unexpected upstream sections")
    for k in before:
        if k in ("RULES","BODY","FPGA") or k.startswith("LUTS/CCD"):
            require(before[k]==original[k],"Upstream protected section differs: "+k)
    require(not m9fw.check_protected(original,before),"Upstream protected data check failed")
    glossary=json.loads((Path(__file__).resolve().parents[1]/"menu.json").read_text())
    a.out.mkdir(parents=True,exist_ok=True)
    work=a.out.parent/"parts";work.mkdir(exist_ok=True)
    with zipfile.ZipFile(a.darkroom) as z:
        ttf=z.read(FONT_ASSET)
        (a.out/"F5.6-OFL.txt").write_bytes(z.read("app/assets/licenses/F5.6-OFL.txt"))
    fonts=[];replacements={};counts={}
    for name in ("FONT1","FONT2"):
        path="GUI/"+name
        new,characters=font_patch(before[path],ttf,name)
        counts[name]="".join(characters)
        (work/name).write_bytes(new)
        replacements[path]=name
        fonts.append(new)
    edits,adds,skips=translations(base,m9fw,glossary,fonts)
    require(sum(map(len,adds.values()))+sum(map(len,edits.values()))>=1,"No translation changes")
    mod={"name":"Darkroom 0.1 hardware candidate: GUI data only",
         "base_sha256":BASE_SHA,"text":edits,"text_add":adds,"replace":replacements}
    (work/"candidate.json").write_text(json.dumps(mod,ensure_ascii=False,indent=2))
    candidate=m9fw.Firmware(base.enc,key=base.key)
    log=m9fw.apply_mod(candidate,mod,str(work))
    for ln in log:print(ln)
    out=candidate.pack();back=m9fw.Firmware(out)
    require(back.pack()==out and m9fw.crc32_raw(out)==0,"Candidate round trip or CRC failed")
    after=leaves(back)
    changes=sorted(k for k in before if before[k]!=after[k])
    require(set(changes)=={"GUI/FONT1","GUI/FONT2","GUI/TRANS"},"Unexpected changes: "+str(changes))
    lines,errors=m9fw.check_limits(back)
    print("\n".join(lines))
    require(not errors and not m9fw.check_protected(original,after) and not m9fw.check_protected(before,after),"Safety checks failed: "+str(errors))
    require(not m9fw.check_l1_targets(before,after),"L1 changed")
    h,langs=m9fw.parse_trans(after["GUI/TRANS"])
    require(m9fw.build_trans(h,langs)==after["GUI/TRANS"],"Translation round trip failed")
    for raw,pairs in langs:
        keys=[k.encode() for k,_ in pairs]
        require(keys==sorted(keys,reverse=True),"Translation sort order")
    (a.out/NAME).write_bytes(out)
    (a.out/"SHA256SUMS.txt").write_text(f"{sha(out)}  {NAME}\n")
    report={"upstream_commit":UPSTREAM_COMMIT,"base_sha256":BASE_SHA,"stock_sha256":STOCK_SHA,
      "sha256":sha(out),"size":len(out),"modified_sections":changes,
      "F5.6_characters":counts,"added_translations":adds,"edited_translations":edits,
      "skipped_translations":skips,"memory_limits":lines,"structural_checks":"passed",
      "upstream_emulator":"not rerun for candidate","real_camera_test":"not performed",
      "color_LUTs":"unchanged upstream; eight Darkroom looks remain desktop only"}
    (a.out/"report.json").write_text(json.dumps(report,ensure_ascii=False,indent=2))
    print("RESULT",NAME,len(out),sha(out), "new Japanese",len(adds.get("jp",{})))

if __name__=="__main__":
    main()
