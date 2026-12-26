"""Build an offline colour proof. No firmware input or camera connection."""
import base64, gzip, hashlib, io, json, sys, zipfile
from pathlib import Path
import numpy as np
from fontTools import subset
from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parent
SOURCE = '85a6bf1ad46f7ad3d5769a17da6fe8cda43bdde30fc5b2d2fb5bc91bf433381b'
IDS = (1, 2, 3, 4, 7, 9, 18, 19)

def b64(data):
    return base64.b64encode(data).decode('ascii')

def load_looks(z):
    result = []
    for idx in IDS:
        path, = [p for p in z.namelist() if p.startswith(f'app/assets/darkroom/LUTs/{idx:02}_') and p.endswith('.cube')]
        lines = z.read(path).decode().splitlines()
        assert 'LUT_3D_SIZE 33' in lines
        title, = [s.split('"')[1] for s in lines if s.startswith('TITLE ')]
        a = np.loadtxt([s for s in lines if s and s[0] in '0123456789.-'])
        assert a.shape == (33**3,3) and np.isfinite(a).all() and 0 <= a.min() <= a.max() <= 1
        result.append((title,a.reshape(33,33,33,3)))
    return result

def pack(looks):
    # Red changes fastest. Delta coding is lossless after quantization to RGB8.
    data = np.rint(np.stack([a for _,a in looks])*255).astype(np.uint8).reshape(-1,3)
    data[1:] = np.diff(data,axis=0)
    return b64(gzip.compress(data.tobytes(),mtime=0))

def subset_font(path, index, chars, label):
    font = TTFont(path, fontNumber=index, recalcTimestamp=False)
    assert font['name'].getDebugName(5).startswith('Version 2.004')
    subsetter = subset.Subsetter()
    subsetter.populate(text=chars)
    subsetter.subset(font)
    assert not {c for c in chars if ord(c)>127 and ord(c) not in font.getBestCmap()}
    for name in (1,3,4,6,16):
        font['name'].setName(label,name,3,1,1033)
    cff = font['CFF '].cff
    cff.fontNames[0]=label
    cff[0].FamilyName=cff[0].FullName=label
    buf=io.BytesIO()
    font.flavor='woff'
    font.save(buf)
    return b64(buf.getvalue())

def main():
    source=Path(sys.argv[1])
    if hashlib.sha256(source.read_bytes()).hexdigest()!=SOURCE:
        raise ValueError('Use the 1.6.0 source archive listed in README.md')
    z=zipfile.ZipFile(source)
    looks=load_looks(z)
    template=(ROOT/'preview.in.html').read_text()
    entries=json.loads((ROOT/'menu.json').read_text())
    assert len(entries)==91
    licenses='\n\n'.join([z.read('app/assets/licenses/'+p+'-OFL.txt').decode() for p in ('F5.6','NotoSansCJK')])
    license_text=licenses+'\n\n'+(ROOT/'Upstream-MIT.txt').read_text()
    replacements={'TERMS':license_text, 'MENU':json.dumps(entries,ensure_ascii=False),
            'TABLES':pack(looks),'NAMES':json.dumps([n for n,a in looks]),
            'LATIN':b64(z.read('app/res/font/f56_regular.otf'))}
    for i,lang in [(0,'ja'),(2,'zh-Hans'),(3,'zh-Hant')]:
        chars=''.join(v[lang] for v in entries.values())+'%×³·,~+▲▼0123456789'+''.join(c for c in template if 0x3000<=ord(c)<=0x9fff)
        replacements[lang]=subset_font(sys.argv[2],i,chars,'DarkroomM9'+str(i))
    for key,value in replacements.items():
        template=template.replace('@@'+key+'@@',value)
    assert '@@' not in template
    (ROOT/'M9-Darkroom.html').write_text(template)
if __name__=='__main__':
    main()
