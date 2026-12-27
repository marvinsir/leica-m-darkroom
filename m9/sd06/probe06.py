"""Separate unit simulation, not the complete capture workflow.
Run the 0.6 shot gates and detach path, with I/O and stock tone abstracted.
"""
from pathlib import Path
from bfasm import Asm
import m9fw,sys,os,struct,tempfile,subprocess
from awbtest import SIM, OBJCOPY, FIS, PROM
import numpy as np
from hashlib import sha256
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT.parent/'firmware'))
from check_camera_residual import jpeg_model
from fit_camera_residual import unpack
BANK=ROOT.parent/'firmware/sd/bank'
BASE,ENTRY,STACK,REC,OUT,TAB=0x20000,0x210000,0x2fe000,0x230000,0x250000,0x270000
def run(host):
    img=bytearray(0x300000-BASE)
    def put(at,data):img[at-BASE:at-BASE+len(data)]=data
    put(BASE,host)
    for addr in (0x7d9dc,0x395c0):
        s=Asm(addr);s.rts();put(addr,s.assemble())
    s=Asm(0xcb10a);s.li('R0',2);s.rts();put(s.org,s.assemble())
    a=Asm(ENTRY)
    a.li('P0',STACK);a.mov('SP','P0');a.mov('FP','P0');a.li('P5',REC)
    def set32(addr,v):
        a.li('P0',addr);a.li('R0',v);a.st32('P0',0,'R0')
    def save(offset,r):
        a.li('P0',OUT);a.st32('P0',offset,r)
    def shot(i,drop=False):
        a.call(0x2db30);a.stb('P5',0x136,'R0');save(i,'R0')
        if drop:a.call(0xb83f8)
        a.call(0x2db66);save(i+4,'R0')
        a.call(0x4a924);save(i+8,'R0')
    set32(0xc0a6c,5)
    set32(REC+0x44c,2)
    shot(0)
    set32(0x4a940,TAB);set32(0x4a944,1)
    shot(12)
    set32(REC+0x44c,5);shot(24)
    set32(REC+0x44c,2);set32(0xc0a6c,2);shot(36)
    set32(0xc0a6c,5);shot(48,True)
    shot(60)
    a.call(0xe1930)
    shot(72)
    for j in range(3):
        a.li('P0',0x4a940);a.ld32('R1','P0',4*j);save(84+4*j,'R1')
    a.li('R0',777);save(96,'R0')
    a.label('halt');a.jump_s('halt')
    put(ENTRY,a.assemble())
    with tempfile.TemporaryDirectory() as tmp:
        d=Path(tmp)
        (d/'rom').write_bytes(img)
        subprocess.run([OBJCOPY,'-I','binary','-O','elf32-bfin','-B','bfin','--change-section-address','.data=0x20000','--rename-section','.data=.text,alloc,load,code,contents','--set-start',hex(ENTRY),'rom','app'],cwd=d,check=True)
        env=dict(os.environ,M9_STOP_AT_HALT='1',M9_MAX_INSNS='1000000',M9_DUMP=str(d/'ram'),M9_FIS=FIS,M9_PROM=PROM,M9_BODY=str(d/'b'),M9_NVRAM=str(d/'n'),M9_RTC=str(d/'r'))
        subprocess.run([SIM,'--environment','operating','--model','bf547','--memory-region','0,0x4000000',str(d/'app')],cwd=d,env=env,timeout=30,check=True)
        with open(d/'ram','rb') as f:
            f.seek(OUT);v=struct.unpack('<25I',f.read(100))
        print('SHOT REGISTERS',v,flush=True)
        off=(2,2,0);on=(68,17,TAB)
        assert v==off+on+(2,5,0)+off+on+off+off+(TAB,0,1,777)
        print('PASS native unmount at exposure, queued look retained, next shot off, remount locked, monochrome and stale mode suppressed')

def enc(host,luts):
    bank=[(p.stem,p.read_bytes()[64:-4]) for p in sorted(BANK.glob("*.M9L")) if p.stem!="SILVER"]
    import jpegencodetest as je
    base=0x1850000
    obj=0x1900000
    record=je.INFO-0x360
    def encode(pixels,con,sat,payload):
        extra=[(0x372f4,bytes.fromhex('00601000')),
               (record+0x136,struct.pack('<bb',con,sat)),(record+0x13a,bytes([0])),
               (base,luts),(0x4a940,struct.pack('<II',0x1a00000,1)),(0x1a00000,payload),(0xe2fb8,struct.pack('<I',obj)),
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
        print('PASS BF547 JPEG model',name,sha256(result).hexdigest(),flush=True)
    assert len(unique)==len(bank)

    print('PASS all 7 JPEG encodes byte-identical to arithmetic model')
if __name__=='__main__':
    fw=m9fw.Firmware(Path(sys.argv[1]).read_bytes())
    h=m9fw.find(fw.tree,'BF547').data
    run(h)
    enc(h,m9fw.find(fw.tree,'LUTS/PROCESS/LUTS').data)
