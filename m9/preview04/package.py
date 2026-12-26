"""Create deterministic release assets. Only original color data, tools and guides."""
import base64,hashlib,json,sys,zipfile
from pathlib import Path
here=Path(__file__).resolve().parent
sd=here.parent/'firmware/sd'
sys.path.append(str(sd))
import m9l
def sha(data):return hashlib.sha256(data).hexdigest()
def makezip(path,files):
    files=dict(files)
    files['SHA256SUMS.txt']=''.join(sha(v)+'  '+k+'\n' for k,v in sorted(files.items())).encode()
    with zipfile.ZipFile(path,'w') as z:
        for n,b in sorted(files.items()):
            assert not n.lower().endswith(('.upd','.apk','.m9f'))
            z.writestr(zipfile.ZipInfo(n,(2026,12,27,0,0,0)),b,zipfile.ZIP_DEFLATED,compresslevel=7)
    with zipfile.ZipFile(path) as z:
        assert not z.testzip() and all(z.read(k)==v for k,v in files.items())
    print(path,len(files),sha(path.read_bytes()))
def generate(source,tools,out,preview=False):
    assert sha(source.read_bytes())=='85a6bf1ad46f7ad3d5769a17da6fe8cda43bdde30fc5b2d2fb5bc91bf433381b'
    out.mkdir(exist_ok=True)
    catalog=json.loads((here/'looks.json').read_text())
    notes=[v.split('|') for v in (here/'looks.txt').read_text('utf8').splitlines()]
    assert len(notes)==40 and all(len(n)==3 for n in notes)
    files={}
    rows=[]
    with zipfile.ZipFile(source) as z:
        cubes=sorted(n for n in z.namelist() if n.startswith('app/assets/darkroom/LUTs/') and n.endswith('.cube'))
        assert len(cubes)==40
        for i,c in enumerate(cubes):
            assert Path(c).name.startswith(f'{i+1:02}_')
            data=z.read(c)
            name=next(line for line in data[:1024].decode().splitlines() if line.startswith('TITLE')).split('"')[1]
            rec=catalog.get(name)
            rows.append((name,rec['code'] if rec else '—',*notes[i]))
            if rec:
                blob=(sd/'bank'/rec['file']).read_bytes()
                assert m9l.unpack(blob)[0]==name and sha(blob)==rec['digest']
                rec.update(data=base64.b64encode(blob).decode(),note=notes[i])
                files['LOOKS/'+rec['file']]=blob
                files['ANDROID/'+Path(c).name]=data
    assert len(files)==14
    html=(here/'viewer.in.html').read_text('utf8').replace('__BANK__',json.dumps(catalog,ensure_ascii=False)).encode()
    files['START.html']=html
    (out/'M9-Preview-0.4-p1.html').write_bytes(html)
    for i,lang in enumerate(['zh-Hant','en','ja']):
        heading=['40 款 Android 色彩方案','40 Android looks','Android版の全40種類'][i]
        intro=['代碼表示可供 0.4 建置的色表。破折號表示僅列入 Android 目錄。','A code means the look is available to the 0.4 builder. A dash indicates Android only in this release.','コードのあるものは0.4のビルドに使えます。横線の項目は今回の配布ではAndroid版のみです。'][i]
        desc=['色彩與場景','Color and use','色と使いどころ'][i]
        guide=f'# {heading}\n\n{intro}\n\n| # | Look | 0.4 | {desc} |\n|---|---|---|---|\n'
        guide+=''.join(f'| {j+1:02} | {r[0]} | {r[1]} | {r[i+2]} |\n' for j,r in enumerate(rows))
        filename='Color-'+lang+'.md'
        files[filename]=guide.encode()
        if preview:(here/filename).write_bytes(files[filename])
        else:assert (here/filename).read_bytes()==files[filename]
    if preview:return
    for path in ['README.md','Guide-zh-Hant.md','Guide-en.md','Guide-ja.md','looks.json','builds.json','build04.py','CREDITS.md']:
        files[path]=(here/path).read_bytes()
    files['m9l.py']=(sd/'m9l.py').read_bytes()
    files['Upstream-MIT.txt']=(here.parent/'Upstream-MIT.txt').read_bytes()
    files['F5.6-OFL.txt']=(sd.parent/'F5.6-OFL.txt').read_bytes()
    files['ZexinLiu725-MIT.txt']=(sd/'ZexinLiu725-MIT.txt').read_bytes()
    for name,h in [('m9fw.py','a0848c6c8e90fdd42e4622577575d925d4c2a9d8374c6013c582774438669292'),('deadcode.py','0d431de16a6f06cfaea134c758991cc63e2d23c56b350fb2e0dbecd6e0326b1e')]:
        b=(tools/name).read_bytes()
        assert sha(b)==h
        files['tools/'+name]=b
    makezip(out/'M9-SD-Color-0.4-p1.zip',files)
    posters={f'Poster-{lang}.jpg':(here/f'Poster-{lang}.jpg').read_bytes() for lang in ['zh-Hant','en','ja']}
    makezip(out/'M9-Posters-Guides-0.4-p1.zip',{**posters,**{k:v for k,v in files.items() if k.endswith('.md')}})
    for n,b in posters.items():(out/n).write_bytes(b)
if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions required')
    generate(*map(Path,sys.argv[1:4]),preview='--preview' in sys.argv)
