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

# Simulator only. Reuse *only* the About view's row span for a validator,
# and compare to a fixed 64-byte header in its string pool. This experiment
# accepts one exact title, with the v1 layout and reserved bits enforced.
TABLE=0xd3f4c
STRINGS=0x3a64c

def validator():
    a=Asm(TABLE)
    a.mov('P0','P4')
    a.li('P1',STRINGS)
    a.li('R1',16)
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
    a.mov('R0','P4')
    a.add7('R0',32)
    a.add7('R0',32)
    a.rts()
    a.label('reject')
    a.li('R0',0)
    a.rts()
    code=a.assemble()
    assert len(code)<=140,len(code)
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
    header=m9l.pack('Tokyo Night',bytes(m9l.PAYLOAD_BYTES))[:64]
    checker=validator()
    overlay[TABLE-BASE:TABLE-BASE+len(checker)]=checker
    overlay[STRINGS-BASE:STRINGS-BASE+72]=header+struct.pack('<II',(~m9l.MASK)&0xffffffff,0xedb88320)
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
        try:
            title,payload=m9l.unpack(readback)
        except ValueError:
            assert not accept
            title='fallback'
        else:
            assert accept and payload==m9l.read_file(ROOT/'bank/TOKYO.M9L')[1]
        print(f'PASS BF547 mount {name}: {n} bytes, native payload {ptr:#x}, host check {title}',flush=True)

if __name__=='__main__':
    if not __debug__: raise RuntimeError('assertions required')
    upd=Path(sys.argv[1]).resolve()
    good=(ROOT/'bank/TOKYO.M9L').read_bytes()
    def mutate(idx,mask):
        b=bytearray(good)
        b[idx]^=mask
        b[-4:]=struct.pack('<I',m9l.raw_crc(b[:-4]))
        assert m9l.raw_crc(b)==0
        return bytes(b)
    for name,data in [('valid',good),('bad_header_crc_ok',mutate(24,1)),('bad_padding_crc_ok',mutate(63,1)),('bad_first_node_crc_ok',mutate(64,128)),('bad_last_node_crc_ok',mutate(-5,128)),('missing',None),('short',good[:-1]),
                      ('oversized',good+bytes(80)),('damaged',good[:80]+bytes([good[80]^1])+good[81:])]:
        run(upd,name,data,name=='valid')
