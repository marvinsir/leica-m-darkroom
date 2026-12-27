"""Build a standalone seven-profile selector with no network calls."""
import base64, hashlib,json,sys
from pathlib import Path
root=Path(__file__).resolve().parent
ref=root.parent/'preview04'
bank=root.parent/'firmware/sd/bank'
def generate(dest):
    cat=json.loads((ref/'looks.json').read_text())
    notes=(ref/'looks.txt').read_text().splitlines()
    descriptions={title:notes[i].split('|') for title,i in zip(cat,(0,1,2,3,8,17,18),strict=True)}
    for num,(title,rec) in enumerate(cat.items(),1):
        b=(bank/rec['file']).read_bytes()
        assert len(b)==6152 and hashlib.sha256(b).hexdigest()==rec['digest']
        folder=dest/'LOOKS'/('%02d-'%num+title.replace(' ','-'))
        folder.mkdir(exist_ok=True,parents=True)
        (folder/'M9LOOK.M9L').write_bytes(b)
        rec.update(data=base64.b64encode(b).decode(),note=descriptions[title])
    html=(root/'viewer.in.html').read_text()
    assert len(cat)==7 and html.count('__BANK__')==1
    (dest/'START.html').write_text(html.replace('__BANK__',json.dumps(cat,ensure_ascii=False)))
if __name__=='__main__':generate(Path(sys.argv[1]))
