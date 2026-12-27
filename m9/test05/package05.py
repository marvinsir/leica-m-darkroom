"""Reproducible test kit with a single hash-pinned updater and three guides."""
from pathlib import Path
import json,hashlib,zipfile,sys
root=Path(__file__).resolve().parent
repo='https://github.com/marvinsir/leica-m-darkroom'
tag='m9-v0.5-test.1'
langs=['zh-Hant','en','ja']
def sha(blob):return hashlib.sha256(blob).hexdigest()
def sums(files):return ''.join(sha(v)+'  '+k+'\n' for k,v in sorted(files.items())).encode()
def package(base,out):
    meta=json.loads((root/'report.json').read_text())
    upd=base/'M9-3_005.UPD'
    b=upd.read_bytes()
    if len(b)!=9555428 or sha(b)!=meta['sha256'] or meta['sha256']!='912fd6a58a6c99bc2351562c2729c019882010c3b858dd782ba9635e8db935bb':raise ValueError('UPD mismatch')
    out.mkdir(exist_ok=False)
    files={upd.name:b,'READ-FIRST.txt':('0.5 · UNOFFICIAL · HARDWARE UNTESTED · M9 / M-E Typ 220 ONLY\n請先閱讀 Guide-zh-Hant.md。請勿用工作機。\nRead Guide-en.md first. A failed update may prevent recovery.\n必ず Guide-ja.md をお読みください。実機未検証です。\n'+repo+'/actions/runs/52056508469\n').encode()}
    for p in [root/'CREDITS.md',root/'About.png',root/'report.json',root/'Release.md',root.parent/'Upstream-MIT.txt',root.parent/'firmware/F5.6-OFL.txt']+[root/('Guide-'+x+'.md') for x in langs]:
        files[p.name]=p.read_bytes()
    files['SHA256SUMS.txt']=sums(files)
    path=out/'M9-UI-0.5-Test1.zip'
    with zipfile.ZipFile(path,'w') as z:
        for key,data in sorted(files.items()):
            z.writestr(zipfile.ZipInfo(key,(2026,12,27,0,0,0)),data)
    with zipfile.ZipFile(path) as z:
        if z.testzip() or [k for k in z.namelist() if k.lower().endswith('.upd')]!=[upd.name] or any(z.read(k)!=v for k,v in files.items()): raise ValueError('ZIP')
    for lang in langs:
        name='M9-05-'+lang+'.jpg'
        (out/name).write_bytes((root/name).read_bytes())
    (out/'SHA256SUMS.txt').write_bytes(sums({p.name:p.read_bytes() for p in out.iterdir()}))
    print(sha(path.read_bytes()),path)
def wiki(w):
    url=repo+'/releases/tag/'+tag
    raw='https://raw.githubusercontent.com/marvinsir/leica-m-darkroom/'+tag+'/m9/test05/'
    entry='## [M9 0.5 · Camera Test 1]('+url+')\n\n5207 · 800T　|　實機未驗證 · Hardware untested · 実機未検証\n\n'
    entry+=' · '.join('['+label+']('+repo+'/wiki/M9-05-'+lang+')' for lang,label in zip(langs,['繁體中文','English','日本語']))+'\n\n'
    concept=w/'M9-Philosophy.md'
    if concept.exists() and concept.read_text()!=(root/'Philosophy.md').read_text():raise ValueError(concept)
    concept.write_text((root/'Philosophy.md').read_text())
    entry+='[理念 · Philosophy · コンセプト]('+repo+'/wiki/M9-Philosophy)\n\n'
    for lang in langs:
        page=w/('M9-05-'+lang+'.md')
        guide=(root/('Guide-'+lang+'.md')).read_text()
        guide+='\n![About – simulator]('+raw+'About.png)\n\n![Poster]('+raw+'M9-05-'+lang+'.jpg)\n\n[Photo © Andrew Xu · CC BY-SA 2.0 · Credits]('+repo+'/blob/'+tag+'/m9/test05/CREDITS.md)\n'
        if page.exists() and page.read_text()!=entry+guide:raise ValueError(page)
        page.write_text(entry+guide)
    for key in ('Home','M9-Darkroom-Edition'):
        p=w/(key+'.md')
        old=p.read_text()
        if url not in old:p.write_text(entry+old if key!='Home' else old+'\n\n'+entry)
if __name__=='__main__':
    package(Path(sys.argv[1]),Path(sys.argv[2]))
    if len(sys.argv)>3:wiki(Path(sys.argv[3]))
