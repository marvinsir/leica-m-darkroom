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
    name=Path(tmp)/'M9BANK.M9B'
    name.write_bytes(b)
    subprocess.run(['mcopy','-i',str(sd)+'@@4194304',str(name),'::M9BANK.M9B'],check=True)
def shoot(upd,kind):
    from build07 import BANK as blob
    slot={'OFF':0,'CCD':1,'TOKYO':4,'TUNGSTEN':7,'BAD':3,'NONE':1,'MENU':7}[kind]
    b={'NONE':None,'BAD':blob[:-1]+bytes([blob[-1]^1])}.get(kind,blob)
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
                def status(name):
                    ptr,ready,look=e.peek(0x4a940,0x4a944,0xc0a6c)
                    print(name,hex(ptr),ready,look,flush=True)
                    assert ready==int(kind not in ('BAD','NONE')) and bool(ptr)==bool(ready)
                    return look
                assert status('start')==0
                if slot:
                    e.tap('menu');e.wheel(-4);e.tap('set')
                    for i in (range(1,8) if kind=='MENU' else [slot]):
                        e.tap('set')
                        view=e.wheel(1 if kind=='MENU' else slot)
                        pick=e.tap('set')
                        if kind=='MENU':
                            photo(view,'MENU'+str(i));photo(pick,'PICK'+str(i))
                        assert status('pick')==i
                    e.half()
                    if kind=='MENU':
                        e.off();e.ready()
                        assert status('reboot')==7
                        e.off()
                        print('PASS seven selections, reboot remembers T500',flush=True)
                        return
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
        refs=json.loads((Path(__file__).resolve().parents[1]/'sd06/verification.json').read_text())['capture_sha256']
        assert sha(pix.tobytes())==refs['OFF']['dng_sensor']
        if kind in refs:
            assert sha(thumb.tobytes())==refs[kind]['thumbnail']
            assert sha(im.tobytes())==refs[kind]['jpeg_decoded_pixels']
        else:
            assert kind=='TUNGSTEN' and 'tone table 64, matrix 17' in log
            assert sha(im.tobytes()) not in [x['jpeg_decoded_pixels'] for x in refs.values()]

def mount(upd):
    from build07 import BANK as good,SLOT
    files=[('valid',good,True),('swapped',good[SLOT:]+good[:SLOT],False),('missing',None,False),('short',good[:-1],False),('long',good+b'x',False),('damage',good[:-6]+bytes([good[-6]^1])+good[-5:],False)]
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
                    assert ptr%4==0 and 64<ptr<0x4000000-len(good)
                    ram.seek(ptr)
                    assert ram.read(len(good)-64)==b[64:]
    print('PASS bank valid 5 rejected')
def quick(upd):
    from build07 import BANK as blob
    with tempfile.TemporaryDirectory() as tmp:
        d=Path(tmp)
        src=d/'chart.dng'
        chart(src)
        e=ct.Cam(str(upd),tmp,str(src))
        insert(e.sd,blob,d)
        with e:
            def verify(i):
                val=e.peek(0xc0a6c,0x4a944)
                print('quick',i,val,flush=True)
                assert val==[i,1]
            e.ready()
            verify(0)
            e.down('key_x');e.sleep(600)
            photo(e.settle(),'QUICK0')
            photo(e.tap('left'),'QUICK1')
            for i in range(1,8):
                frame=e.wheel(1)
                if i in (1,4,7):photo(frame,'QUICKL'+str(i))
                verify(i)
            e.wheel(-3);verify(4)
            e.up('key_x');e.sleep(1000)
            e.off();e.ready();verify(4)
            photo(e.tap('info'),'INFO4')
            e.down('key_x');e.sleep(600)
            photo(e.settle(),'RECALL')
            e.wheel(-4);verify(0)
            e.up('key_x');e.sleep(1000)
            e.off();e.ready();verify(0)
            e.off()
            assert not e.crashed()
            print('PASS DELETE wheel, TYO recall, Off recall')

if __name__=='__main__':
    assert __debug__
    upd=Path(sys.argv[1]).resolve()
    if sys.argv[2]=='mount':mount(upd)
    elif sys.argv[2]=='quick':quick(upd)
    else:shoot(upd,sys.argv[2])
