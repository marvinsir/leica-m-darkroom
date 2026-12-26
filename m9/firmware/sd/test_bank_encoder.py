"""Check each bank payload in the existing JPEG slot, in a separate simulator.
Test input is injected into virtual RAM before encoding, never into an UPD.
"""
import hashlib
import json
from pathlib import Path
import struct
import sys
import numpy as np
import m9l
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT.parent))
from check_camera_residual import jpeg_model, upstream_models
from fit_camera_residual import correction, unpack

def check_models(tools):
    models=upstream_models(tools/'lookfix.py')
    rng=np.random.default_rng(532)
    rgb=np.vstack([rng.integers(0,256,(100000,3)),np.repeat(np.arange(256)[:,None],3,1)]).astype(np.uint8)
    result=[]
    bank=ROOT/'bank'
    for rec in json.loads((bank/'manifest.json').read_text())['looks']:
        name,blob=m9l.read_file(bank/rec['file'])
        assert hashlib.sha256(blob).hexdigest()==rec['residual_sha256']
        t=unpack(blob)
        assert np.array_equal(correction(rgb.astype(np.int64),t),models['model_thumb'](rgb,blob))
        result.append((name,blob))
    print('PASS thumbnail model comparison',len(result),'tables x',len(rgb),'samples')
    return result

def run(tools,upd,bank):
    sys.path.insert(0,str(tools))
    import jpegencodetest as je
    import m9fw
    raw=upd.read_bytes()
    assert hashlib.sha256(raw).hexdigest()=='153b7a12f93432c33811f27e11b93046b1aa1d905bed64116ddeb377ceac068b'
    fw=m9fw.Firmware(raw)
    host=m9fw.find(fw.tree,'BF547').data
    luts=m9fw.find(fw.tree,'LUTS/PROCESS/LUTS').data
    start=0x878c0
    assert luts[start:start+6084]==dict(bank)['CCD Classic']
    base=0x1850000
    obj=0x1900000
    record=je.INFO-0x360
    def encode(pixels,con,sat,payload):
        extra=[(0x372f4,bytes.fromhex('00601000')),
               (record+0x136,struct.pack('<bb',con,sat)),(record+0x13a,bytes([0])),
               (base,luts),(base+start,payload),(0xe2fb8,struct.pack('<I',obj)),
               (obj+0x5d7d,b'\1'),
               (obj+0x5f2c,b''.join(struct.pack('<I',base+0x648c0+i*2048) for i in range(20)))]
        return je.encode(host,je.fm_set(host),*pixels,look=0,extra=extra)[0]
    rng=np.random.default_rng(27)
    def plane(w):
        v=rng.integers(0,256,(48,32)).repeat(2,0).repeat(w,1)
        return np.clip(v+rng.integers(-12,13,v.shape),0,255).astype(np.uint8)
    pixels=plane(4),plane(2),plane(2)
    unique=set()
    for name,blob in bank:
        result=encode(pixels,68,17,blob)
        reference=encode(jpeg_model(*pixels,unpack(blob)),2,2,blob)
        assert result==reference and len(result)>100,name
        unique.add(result)
        print('PASS BF547 JPEG model',name,hashlib.sha256(result).hexdigest(),flush=True)
    assert len(unique)==len(bank)
    for label,con,sat in [('Disabled',2,2),('800T',62,14)]:
        assert encode(pixels,con,sat,bank[0][1])==encode(pixels,con,sat,bank[-1][1])
        print('PASS invariant',label)

if __name__=='__main__':
    if not __debug__:raise RuntimeError('assertions required')
    tools=Path(sys.argv[1]).resolve()
    bank=check_models(tools)
    if len(sys.argv)>2: run(tools,Path(sys.argv[2]),bank)
