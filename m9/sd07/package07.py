"""Pack the exact simulator-tested kit. Keep field guides separate from the frozen ZIP."""
import sys,json
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED
from hashlib import sha256

if not __debug__:
    raise RuntimeError("Enable assertions for packaging")
P=Path(__file__).resolve().parent
T,frozen,out=map(Path,sys.argv[1:])
NAME='M9-3_007.UPD'
BANKNAME='M9BANK.M9B'
EXPECTED='085e1f77ec927541fff3d2ed0bf7c8b6bf41c5658a921e022f1f256338012f76'
digs=lambda b:sha256(b).hexdigest()
info=json.loads((P/'verification.json').read_text())
assert info['hardware_validated'] is False
assert set(info['passed'])==set('MENU quick probe CCD TOKYO TUNGSTEN OFF BAD NONE mount upgrade rollback'.split())
b=(T/NAME).read_bytes()
BANK=(T/BANKNAME).read_bytes()
assert len(b)==9555428 and digs(b)==info['firmware_sha256']
assert len(BANK)==43064 and digs(BANK)==info['bank_sha256']
files={}
for f in ['README.md','Guide-zh-Hant.md','Guide-en.md','Guide-ja.md','CREDITS.md','verification.json']:
    files[f]=(frozen/f).read_bytes()
for k in ['Upstream-MIT.txt','firmware/F5.6-OFL.txt','firmware/sd/ZexinLiu725-MIT.txt']:
    files[Path(k).name]=(P.parent/k).read_bytes()
for k in ['MENU1','MENU7','PICK7','QUICK0','QUICK1','QUICKL7','RECALL']:
    data=(P/'MENU'/(k+'.png')).read_bytes()
    assert data[:4]==b'\x89PNG'
    files['MENU/'+k+'.png']=data
files['FIRMWARE/'+NAME]=b
files['SHOOTING/'+BANKNAME]=BANK
files['SHA256SUMS.txt']=''.join(f'{digs(files[k])}  {k}\n' for k in sorted(files)).encode()
out.mkdir(exist_ok=True,parents=True)
path=out/'M9-SD-Only-0.7-Test1.zip'
with ZipFile(path,'x') as z:
    for k,v in files.items():
        entry=ZipInfo(k,(2026,12,28,4,0,0))
        entry.external_attr=0o100644<<16
        z.writestr(entry,v,compress_type=ZIP_DEFLATED,compresslevel=9)
with ZipFile(path) as z:
    assert z.testzip() is None and z.namelist()==list(files)
    for row in z.read('SHA256SUMS.txt').decode().splitlines():
        dg,name=row.split('  ')
        assert digs(z.read(name))==dg
print(path,len(files),path.stat().st_size,digs(path.read_bytes()))
assert digs(path.read_bytes())==EXPECTED
