"""Read-only SD experiment in LiJianle's BF547 simulator. No updater export.

Temporary simulator app overlay, stops as soon as the read completes.
Uses the About renderer's span only in the isolated VM. No setting, colour
pointer or image-processing state is ever published by the probe.
"""
import os
from pathlib import Path
import struct
import subprocess
import sys
import tempfile
import hashlib
import json
SD=Path(__file__).resolve().parents[1]/'firmware'/'sd'
sys.path.insert(0,str(SD))
import m9l
from bfasm import Asm
import m9fw
import mksd

ROOT=Path(__file__).resolve().parent
UP=Path(m9fw.__file__).resolve().parents[1]
SOURCE='153b7a12f93432c33811f27e11b93046b1aa1d905bed64116ddeb377ceac068b'
BASE=0x20000
SITE=0x38a76
CURRENT=0x395c0
SCRATCH=0xa573a

# Isolated VM. Never render About or export this memory overlay.
# Check the 32-byte binary header, never display card-provided titles.
# A catalogue of raw CRCs is a format check only, not authentication.
CATALOG=json.loads((SD.parents[0].parent/'preview04/looks.json').read_text())
def profiles():
    for title,entry in CATALOG.items():
        blob=(SD/'bank'/entry['file']).read_bytes()
        assert hashlib.sha256(blob).hexdigest()==entry['digest']
        assert m9l.unpack(blob)[0]==title
        yield title,blob
BANK=dict(profiles())
CRCS=[blob[-4:] for blob in BANK.values()]
assert len(set(CRCS))==len(CRCS)==7
TABLE=0xd3f4c
STRINGS=0x3a64c

def validator():
    a=Asm(TABLE)
    a.mov('P0','P4')
    a.li('P1',STRINGS)
    a.li('R1',8)
    a.label('header')
    a.ld32('R2','P0')
    a.ld32('R3','P1')
    a.cmp('R2','==','R3')
    a.if_cc('reject',neg=True)
    a.add7('P0',4)
    a.add7('P1',4)
    a.add7('R1',-1)
    a.cmp('R1','==',0)
    a.if_cc('header',neg=True)
    a.add7('P0',32)  # title bytes are never interpreted by the VM
    a.li('R1',m9l.NODES)
    a.ld32('R3','P1')
    a.label('word')
    a.ld32('R2','P0')
    a.and_('R2','R2','R3')
    a.cmp('R2','==',0)
    a.if_cc('reject',neg=True)
    a.add7('P0',4)
    a.add7('R1',-1)
    a.cmp('R1','==',0)
    a.if_cc('word',neg=True)
    a.mov('P0','P4')
    a.li('R1',m9l.FILE_BYTES)
    a.li('R0',0)
    a.ld32('R3','P1',4)
    a.label('byte')
    a.ldb('R2','P0')
    a.add7('P0',1)
    # x XOR y = (x | y) - (x & y)
    a.or_('R4','R0','R2')
    a.and_('R0','R0','R2')
    a.sub('R0','R4','R0')
    a.li('R2',8)
    a.label('bit')
    a.btst('R0',0)
    a.if_cc('clear',neg=True)
    a.lsr('R0',1)
    a.or_('R4','R0','R3')
    a.and_('R0','R0','R3')
    a.sub('R0','R4','R0')
    a.jump_s('next')
    a.label('clear')
    a.lsr('R0',1)
    a.label('next')
    a.add7('R2',-1)
    a.cmp('R2','==',0)
    a.if_cc('bit',neg=True)
    a.add7('R1',-1)
    a.cmp('R1','==',0)
    a.if_cc('byte',neg=True)
    a.cmp('R0','==',0)
    a.if_cc('reject',neg=True)
    a.jump_l(STRINGS+68)
    a.label('reject')
    a.li('R0',0)
    a.rts()
    code=a.assemble()
    assert len(code)<=140,len(code)
    return code

def match_footer():
    a=Asm(STRINGS+68)
    a.add7('P0',-4)
    a.ld32('R2','P0')
    a.add7('P1',8)
    a.li('R1',7)
    a.label('lookup')
    a.ld32('R3','P1')
    a.cmp('R2','==','R3')
    a.if_cc('hit')
    a.add7('P1',4)
    a.add7('R1',-1)
    a.cmp('R1','==',0)
    a.if_cc('lookup',neg=True)
    a.li('R0',0)
    a.rts()
    a.label('hit')
    a.mov('R0','P4')
    a.add7('R0',32)
    a.add7('R0',32)
    a.rts()
    code=a.assemble()
    assert len(code)<=38,len(code)
    return code

def fixture(host):
    orig=Asm(SITE)
    orig.call(CURRENT)
    assert host[SITE-BASE:SITE-BASE+4]==orig.assemble()
    a=Asm(SCRATCH)
    a.link(16)
    a.call(CURRENT)  # retain the step-141 card handler including its profile handling
    a.la('P5','result')
    a.li('R0',m9l.READ_LIMIT)
    a.call(0xc5540)
    a.st32('P5',0,'R0')
    a.cmp('R0','==',0)
    a.if_cc('finish')
    a.mov('P4','R0')
    a.la('R0','file')
    a.la('R1','mode')
    a.call(0xa7c8c)
    a.cmp('R0','==',0)
    a.if_cc('finish')
    a.mov('R7','R0')
    a.mov('R1','P4')
    a.li('R2',m9l.READ_LIMIT)
    a.call(0xa81cc)
    a.st32('P5',4,'R0')
    a.mov('R0','R7')
    a.call(0xa7a0c)
    a.li('R0',1)
    a.st32('P5',8,'R0')
    a.ld32('R0','P5',4)
    a.li('R1',m9l.FILE_BYTES)
    a.cmp('R0','==','R1')
    a.if_cc('finish',neg=True)
    a.call(TABLE)
    a.st32('P5',16,'R0')
    a.label('finish')
    a.li('R0',37)
    a.st32('P5',12,'R0')
    a.label('stop')
    a.jump_s('stop')
    a.label('file')
    a.data(b'\\M9LOOK.M9L\0')
    a.label('mode')
    a.data(b'rb\0')
    a.align(4)
    a.label('result')
    a.data(bytes(20))
    code=a.assemble()
    assert len(code)<=182
    overlay=bytearray(host)
    header=next(iter(BANK.values()))[:32]
    checker=validator()
    overlay[TABLE-BASE:TABLE-BASE+len(checker)]=checker
    constants=header+struct.pack('<II',(~m9l.MASK)&0xffffffff,0xedb88320)+b''.join(CRCS)+match_footer()
    assert len(constants)<=106
    overlay[STRINGS-BASE:STRINGS-BASE+len(constants)]=constants
    call=Asm(SITE)
    call.call(SCRATCH)
    overlay[SITE-BASE:SITE-BASE+4]=call.assemble()
    overlay[SCRATCH-BASE:SCRATCH-BASE+len(code)]=code
    return bytes(overlay),a.labels['result']

def run(upd,name,contents,accept):
    raw=upd.read_bytes()
    assert hashlib.sha256(raw).hexdigest()==SOURCE
    overlay,result=fixture(m9fw.find(m9fw.Firmware(raw).tree,'BF547').data)
    with tempfile.TemporaryDirectory() as tmp:
        d=Path(tmp)
        sd=d/'virtual.img'
        mksd.fat32_image(str(sd),4096,'DMTEST')
        if contents is not None:
            (d/'M9LOOK.M9L').write_bytes(contents)
            subprocess.run(['mcopy','-i',str(sd)+'@@4194304',str(d/'M9LOOK.M9L'),'::M9LOOK.M9L'],check=True)
        subprocess.run([sys.executable,str(UP/'emu/mkflash.py'),str(upd),'--out',tmp],
                       check=True,stdout=subprocess.DEVNULL)
        (d/'probe.bin').write_bytes(overlay)
        env=dict(os.environ,M9_APP=str(d/'probe.bin'),M9_FLASH=str(d/'flash.bin'),
                 M9_SD=str(sd),M9_DUMP=str(d/'ram'),M9_STOP_AT_HALT='1',
                 M9_MAX_INSNS='140000000',M9_TIMER_DIV='4',M9_TRACE_PCS='38a76,395c0,a573a')
        proc=subprocess.run(['sh',str(UP/'emu/run.sh')],env=env,cwd=UP,timeout=120,
                            stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
        try:
            assert proc.returncode==0
            with (d/'ram').open('rb') as ram:
                ram.seek(result)
                addr,n,closed,done,ptr=struct.unpack('<5I',ram.read(20))
                assert ptr==(addr+64 if accept else 0),(name,addr,ptr,done)
                if ptr:
                    ram.seek(ptr)
                    assert ram.read(m9l.PAYLOAD_BYTES)==contents[64:-4]
                assert done==37 and 0<addr<0x4000000-m9l.READ_LIMIT and addr%4==0,(name,addr,n,closed,done)
                assert closed==int(contents is not None)
                expected=(contents or b'')[:m9l.READ_LIMIT]
                assert n==len(expected),(n,len(expected))
                ram.seek(addr)
                readback=ram.read(n)
                assert readback==expected
        except Exception:
            print(proc.stdout[-1800:].decode(errors='replace'))
            raise
        if not ptr:
            print('PASS BF547 rejected',name,flush=True)
            return None
        title,payload=m9l.unpack(readback)
        assert readback==BANK[title]
        print('PASS BF547 mounted',title,flush=True)
        return title,payload

def main():
    if not __debug__: raise RuntimeError('assertions required')
    upd=Path(sys.argv[1]).resolve()
    import test_bank_encoder as encoder
    tools=UP/'tools'
    import loader_model as lm
    import io
    # One fixed probe across all cards. Keep a host bridge between two
    # emulators, no claim of a working in-camera buffer lifetime.
    opt=[]
    for title,blob in BANK.items():
        actual=run(upd,title,blob,True)
        assert actual==m9l.unpack(blob)
        opt.append(actual)
    default=lm.Look.read(io.BytesIO(BANK['CCD Classic']))
    loader=lm.Loader(default)
    filename='M9LOOK.M9L'
    def select(blob):
        def opener(name):
            assert name==filename
            return io.BytesIO(blob)
        assert loader.mount([filename] if blob else [],opener)
        if blob:
            assert loader.select(loader.catalog[0].key,opener)=='loaded'
    select(BANK['Tokyo Night'])
    serial=loader.begin()
    select(None)
    assert loader.active==default
    for part in ('thumbnail','jpeg'):
        assert loader.finish(serial,part).title=='Tokyo Night'
    good=BANK['Tokyo Night']
    def mutate(pos):
        b=bytearray(good)
        b[pos]^=128
        b[-4:]=struct.pack('<I',m9l.raw_crc(b[:-4]))
        return bytes(b)
    for label,bad in [('missing',None),('short',good[:-1]),('long',good+b'x'),
                      ('bad_crc',good[:-1]+bytes([good[-1]^1])),
                      ('header',mutate(24)),('reserved_node',mutate(64)),
                      ('unknown_title',mutate(32)),('unlisted',(SD/'bank/SILVER.M9L').read_bytes())]:
        assert run(upd,label,bad,False) is None
        select(None)
        assert loader.active==default
    assert not {'5207','800T'} & set(BANK)
    # The old encoder's 800T check is a negative control on the base only.
    encoder.run(tools,upd,opt)
    print('PASS 7 SD-to-host-to-JPEG cases, 8 VM rejections, host CCD fallback')

if __name__=='__main__':main()
