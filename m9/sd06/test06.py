"""Exercise the unmodified candidate in a virtual camera. No RAM overlay."""
import os,sys,io,tempfile,struct,subprocess,hashlib,base64,json
from pathlib import Path
import numpy as np
from PIL import Image
import captest as ct
import mksd
BANK=Path(__file__).resolve().parents[1]/'firmware/sd/bank'
UP=Path(ct.__file__).resolve().parents[1]
def sha(b):return hashlib.sha256(b).hexdigest()
def chart(p):
    w,h=5216,3472
    a=np.zeros((h,w),'<u2')
    for i,j in [(0,0),(1,0),(0,1),(1,1)]:
        x=np.arange(w//2)[None,:]//130
        y=np.arange(h//2)[:,None]//140
        a[i::2,j::2]=300+((x*(539+i*203)+y*(702+j*419))%10920)
    tags={256:w,257:h,258:16,259:1,262:32803,273:256,277:1,278:h,279:a.nbytes}
    hdr=struct.pack('<2sHIH',b'II',42,8,len(tags))+b''.join(struct.pack('<HHII',k,4,1,v) for k,v in tags.items())
    p.write_bytes(hdr.ljust(256,b'\0')+a.tobytes())
    assert np.array_equal(ct.capture.load(str(p))[0],a)
def photo(f,name):
    o=io.BytesIO()
    Image.fromarray(f).save(o,format='PNG')
    print(name+'='+base64.b64encode(o.getvalue()).decode(),flush=True)
def insert(sd,b,tmp):
    if b is None:return
    name=Path(tmp)/'M9LOOK.M9L'
    name.write_bytes(b)
    subprocess.run(['mcopy','-i',str(sd)+'@@4194304',str(name),'::M9LOOK.M9L'],check=True)
def shoot(upd,kind):
    blob=(BANK/'CCD.M9L').read_bytes()
    b={'CCD':blob,'TOKYO':(BANK/'TOKYO.M9L').read_bytes(),'OFF':blob,'BAD':blob[:-1]+bytes([blob[-1]^1]),'NONE':None}[kind]
    os.environ.update(M9_MSG_LOG='1',M9_MCU_LOG='1')
    with tempfile.TemporaryDirectory() as tmp:
        d=Path(tmp)
        src=d/'chart.dng'
        chart(src)
        e=ct.Cam(str(upd),tmp,str(src))
        insert(e.sd,b,d)
        with e:
            try:
                e.ready()
                e.setup(jpg=True,small=True)
                if kind!='OFF':
                    e.tap('menu')
                    e.wheel(-4)
                    page=e.tap('set')
                    menu=e.tap('set')
                    sd=e.wheel(1)
                    pick=e.tap('set')
                    if kind=='CCD':
                        photo(page,'PAGE')
                        photo(sd,'MENU')
                        photo(pick,'PICK')
                    e.half()
                log=e.shoot(limit=540)
                print([x for x in log.splitlines() if 'capture:' in x][-6:],flush=True)
                e.off()
                files={os.path.basename(k):v for k,v in ct.card_files(e.sd).items()}
                print(list(files),flush=True)
                assert not e.crashed()
            except Exception:
                print(e.log()[-1600:],flush=True)
                raise
        jpg=next(v for k,v in files.items() if k.endswith('.JPG'))
        raw=next(v for k,v in files.items() if k.endswith('.DNG'))
        out=d/'out.dng'
        out.write_bytes(raw)
        pix=ct.capture.load(str(out))[0]
        thumb=ct.tags(raw)[2]
        im=Image.open(io.BytesIO(jpg))
        im.load()
        assert im.size==(1280,864)
        print('CAPTURE',kind,sha(pix.tobytes()),sha(thumb.tobytes()),sha(im.tobytes()),flush=True)
        assert ('tone table 68, matrix 17' in log)==(kind in ('CCD','TOKYO')),kind
def mount(upd):
    files=[(p.stem,p.read_bytes(),p.stem!='SILVER') for p in sorted(BANK.glob('*.M9L'))]
    good=(BANK/'CCD.M9L').read_bytes()
    files += [('missing',None,False),('short',good[:-1],False),('long',good+b'x',False),('damage',good[:400]+bytes([good[400]^1])+good[401:],False)]
    for name,b,ok in files:
        with tempfile.TemporaryDirectory() as tmp:
            d=Path(tmp)
            sd=d/'card.img'
            mksd.fat32_image(str(sd),4096,'DMTEST')
            insert(sd,b,tmp)
            ct.Emu(str(upd),tmp,card=False)
            env=dict(os.environ,M9_FLASH=str(d/'flash.bin'),M9_SD=str(sd),M9_DUMP=str(d/'ram'),M9_STOP_AT_HALT='1',M9_MAX_INSNS='150000000',M9_TIMER_DIV='4')
            p=subprocess.run(['sh',str(UP/'emu/run.sh')],env=env,cwd=UP,timeout=120,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
            with (d/'ram').open('rb') as ram:
                ram.seek(0x4a940)
                ptr,active,epoch=struct.unpack('<III',ram.read(12))
                print(name,hex(ptr),active,epoch,p.returncode,flush=True)
                if bool(ptr)!=ok or active!=int(ok):print(p.stdout[-1200:])
                assert bool(ptr)==ok and active==int(ok)
                if ok:
                    assert ptr%4==0 and 64<ptr<0x4000000-6084
                    ram.seek(ptr)
                    assert ram.read(6084)==b[64:-4]
    print('PASS 7 valid 5 rejected')
if __name__=='__main__':
    assert __debug__
    upd=Path(sys.argv[1]).resolve()
    if sys.argv[2]=='mount':mount(upd)
    else:shoot(upd,sys.argv[2])
