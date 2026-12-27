"""Reproduce the 0.6 Test 1 package from the verified project snapshot."""
from pathlib import Path
from hashlib import sha256
from tempfile import TemporaryDirectory
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED
import sys
from prepare import generate

ROOT = Path(__file__).resolve().parent
FIRMWARE = '6811ff4927cdfe4c88660173bdfab7794da29fe0bcb28e632fd881be13b4f1a5'
PACKAGE = '313f97c42c49947adb3bbb0d1262a26ed625d3290616d35d49e44b8ffd79e613'

def sums(files):
    return ''.join(f'{sha256(files[k]).hexdigest()}  {k}\n' for k in sorted(files)).encode()

def package(upd, out):
    data = upd.read_bytes()
    if sha256(data).hexdigest() != FIRMWARE or len(data) != 9555428:
        raise ValueError('unexpected firmware')
    files = {}
    for key in ['README.md','Guide-zh-Hant.md','Guide-en.md','Guide-ja.md','CREDITS.md','verification.json']:
        files[key] = (ROOT / key).read_bytes()
    # The public download row was added after Test 1 was frozen.
    readme = files['README.md'].decode().split('\n\n')
    if readme[1].startswith('**[0.6 ') and 'releases/download/m9-v0.6-test.1/' in readme[1]:
        del readme[1]
        files['README.md'] = '\n\n'.join(readme).encode()
    for key in ['Upstream-MIT.txt','firmware/F5.6-OFL.txt','firmware/sd/ZexinLiu725-MIT.txt']:
        files[Path(key).name] = (ROOT.parent / key).read_bytes()
    for key in ['1-PAGE','2-MENU','3-PICK']:
        name = f'MENU/{key}.png'
        files[name] = (ROOT / name).read_bytes()
    with TemporaryDirectory() as tmp:
        base = Path(tmp)
        generate(base)
        files['START.html'] = (base / 'START.html').read_bytes()
        # Preserve the original archive order independently of directory enumeration.
        looks = sorted(base.glob('LOOKS/*/M9LOOK.M9L'))
        if len(looks) != 7:
            raise ValueError('unexpected look count')
        for index in [6,1,3,5,4,7,2]:
            p = looks[index-1]
            files[p.relative_to(base).as_posix()] = p.read_bytes()
    files['FIRMWARE/M9-3_006.UPD'] = data
    files['SHA256SUMS.txt'] = sums(files)
    out.mkdir(exist_ok=False)
    path = out / 'M9-SD-Only-0.6-Test1.zip'
    with ZipFile(path,'x') as archive:
        for name,blob in files.items():
            info = ZipInfo(name, (2026,12,27,14,0,0))
            info.external_attr = 0o100644 << 16
            archive.writestr(info,blob,compress_type=ZIP_DEFLATED,compresslevel=9)
    with ZipFile(path) as archive:
        if archive.testzip() or archive.namelist()!=list(files) or any(archive.read(k)!=v for k,v in files.items()):
            raise ValueError('archive mismatch')
    digest = sha256(path.read_bytes()).hexdigest()
    print(digest, path)
    if digest != PACKAGE:
        raise ValueError('archive does not match Test 1')
    (out/'SHA256SUMS.txt').write_bytes(sums({path.name:path.read_bytes()}))

if __name__ == '__main__':
    package(Path(sys.argv[1]), Path(sys.argv[2]))
