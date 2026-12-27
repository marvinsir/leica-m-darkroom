"""0.6 SD-only prototype. One immutable payload per boot. Pinned v0.5 input."""
import sys,struct,hashlib,json,argparse
from pathlib import Path
HERE=Path(__file__).resolve().parent
BASE=0x20000
EXPECTED='912fd6a58a6c99bc2351562c2729c019882010c3b858dd782ba9635e8db935bb'
MOUNT,VALID,AUX=0xe1930,0xe250c,0xb83f8
STATE=0x4a940  # retired 5-entry correction offsets, pointer/ready/generation
NAME='M9-3_006.UPD'
def sha(b):return hashlib.sha256(b).hexdigest()
def loader():
    a=Asm(MOUNT)
    a.push(4,3)
    a.link(0x18)
    a.call(0x395c0)  # stock + existing profile handler
    a.st32('FP',-4,'R0')
    a.li('P5',STATE)
    a.li('R0',0)
    a.st32('P5',4,'R0')
    a.ld32('R0','P5',0)
    a.cmp('R0','==',0)
    a.if_cc('done',neg=True) # published buffers never overwritten
    a.ld32('R6','P5',8)
    a.la('R0','file')
    a.la('R1','mode')
    a.call(0xa7c8c)
    a.cmp('R0','==',0)
    a.if_cc('done')
    a.mov('R7','R0')
    a.li('R0',6153)
    a.call(0xc5540)
    a.mov('P4','R0')
    a.cmp('R0','==',0)
    a.if_cc('close')
    a.mov('R0','R7')
    a.mov('R1','P4')
    a.li('R2',6153)
    a.call(0xa81cc)
    a.mov('R5','R0')
    a.label('close')
    a.mov('R0','R7')
    a.call(0xa7a0c)
    a.mov('R0','P4')
    a.cmp('R0','==',0)
    a.if_cc('done')
    a.li('R1',6152)
    a.cmp('R5','==','R1')
    a.if_cc('free',neg=True)
    a.call(VALID)
    a.cmp('R0','==',0)
    a.if_cc('free')
    a.ld32('R1','P5',8)
    a.cmp('R1','==','R6')
    a.if_cc('free',neg=True)
    a.st32('P5',0,'R0')
    a.ssync()
    a.li('R1',1)
    a.st32('P5',4,'R1')
    a.jump_s('done')
    a.label('free')
    a.mov('R0','P4')
    a.call(0xc558c)
    a.label('done')
    a.ld32('R0','FP',-4)
    a.unlink()
    a.pop(4,3)
    a.rts()
    a.label('file')
    a.data(b'\\M9LOOK.M9L\0')
    a.label('mode')
    a.data(b'rb\0')
    return bytes(a.assemble())

def aux():
    a=Asm(AUX)
    a.li('P0',STATE)
    a.li('R2',0)
    a.st32('P0',4,'R2')
    a.ld32('R2','P0',8)
    a.add7('R2',1)
    a.st32('P0',8,'R2')
    a.jump_l(0x7d9dc)
    a.label('con')
    a.li('P0',STATE)
    a.ld32('R0','P0',4)
    a.cmp('R0','==',0)
    a.if_cc('off')
    a.li('P0',0xc0a6c)
    a.ld32('R0','P0')
    a.li('R1',5)
    a.cmp('R0','==','R1')
    a.if_cc('off',neg=True)
    a.jump_l(0x2db3e)
    a.label('off')
    a.jump_l(0x2db62)
    a.label('sat')
    # use this frame's contrast decision even if unmounted after sampling
    a.ldb('R1','P5',0x136,signed=True)
    a.add7('R1',-45)
    a.cmp('R1','<',0)
    a.if_cc('normal')
    a.li('R1',5)
    a.jump_l(0x2db80)
    a.label('normal')
    a.rts()
    b=bytes(a.assemble())
    return b,a.labels

def build(raw,m):
    assert sha(raw)==EXPECTED
    fw=m.Firmware(raw)
    def leaves(f):return {k:n.data for k,n in m.walk(f.tree) if not n.is_dir}
    old=leaves(fw)
    h=bytearray(old['BF547'])
    key='LUTS/PROCESS/LUTS'
    l=bytearray(old[key])
    spans=[]
    def put(x,b,room=None):
        n=room or len(b)
        assert len(b)<=n and all(x+n<=s or x>=s+k for s,k in spans),(hex(x),len(b),n)
        spans.append((x,n))
        h[x-BASE:x-BASE+n]=b.ljust(n,b'\0')
    def transfer(x,dest,call=False):
        a=Asm(x)
        (a.call if call else a.jump_l)(dest)
        put(x,bytes(a.assemble()))
    # Retire 800T's halo pixel path, chaining to upstream colour correction.
    transfer(0x57d3c,0xd1d40,True)
    transfer(0x904a6,0x4a954,True)
    # Retain the existing zero-count early exit in hs_px and hs_end.
    assert h[0x368bc-BASE:0x368bc-BASE+24]==bytes(24)
    state=bytes(20)
    put(STATE,state)
    # Selection 0 (normal) / 5 (SD), zero row terminator.
    assert struct.unpack_from('<I',h,0x6d344-BASE)[0]==2
    put(0x6d340,bytes(20))
    put(0x6d3a4,b'SD\0\0\0')
    put(0xc0ae5,bytes(5))
    put(0x904c8,bytes(6))
    put(h.index(b'Unofficial 0.5\0')+BASE,b'Unofficial 0.6\0')
    # Both JPEG and thumbnail get the same immutable DRAM payload.
    a=Asm(0x4a924)
    a.li('R1',17)
    a.cmp('R0','==','R1')
    a.if_cc('none',neg=True)
    a.li('P0',STATE)
    a.ld32('R0','P0')
    a.rts()
    a.label('none')
    a.li('R0',0)
    a.rts()
    put(0x4a924,bytes(a.assemble()),28)
    a=Asm(0x4a8e0)
    a.mov('R7','R0')
    a.jump_s(0x4a90a)
    put(0x4a8e0,bytes(a.assemble()),40)
    a=Asm(0x4a980)
    a.mov('R3','R0')
    a.jump_s(0x4a990)
    put(0x4a980,bytes(a.assemble()),16)
    code,entries=aux()
    put(AUX,code,134)
    transfer(0x2db30,entries['con'])
    transfer(0x2db72,entries['sat'])
    transfer(0x3897a,AUX,True)
    transfer(0x38a76,MOUNT,True)
    code=loader()
    put(MOUNT,code,256)
    vm.TABLE=VALID
    vm.STRINGS=VALID+136
    table=vm.validator()
    ctrl=next(iter(vm.BANK.values()))[:32]+struct.pack('<II',(~vm.m9l.MASK)&0xffffffff,0xedb88320)+b''.join(vm.CRCS)+vm.match_footer()
    assert len(table)==136 and len(ctrl)==106
    put(VALID,table+ctrl,296)
    # Remove ALL five upstream tone, matrix and residual sets. Neutral
    # baselines are needed by the image chip even with SD-only correction.
    for i in range(5):
        for j in range(2):
            d=0x648c0+2048*(60+2*i+j)
            s=0x648c0+2048*(2+10*j)
            l[d:d+2048]=old[key][s:s+2048]
            d=0xb44+36*(13+5*j+i)
            s=0xb44+36*(2+5*j)
            pair=old[key][s:s+36]
            l[d:d+36]=pair
            v=struct.unpack('<18h',pair)
            put(0x6d3ac+18*(i+j*5),struct.pack('<9h',*((x+y)//2 for x,y in zip(v,v[9:]))))
    for pos in (0x5000,0x66f4,0x7de8,0x94dc,0x878c0):
        l[pos:pos+6084]=bytes(6084)
    assert l[0x1000:0x5000]==old[key][0x1000:0x5000]
    assert len(h)==len(old['BF547']) and len(l)==len(old[key])
    for name,d in [('BF547',h),(key,l)]:m.find(fw.tree,name).data=bytes(d)
    out=fw.pack()
    back=m.Firmware(out)
    new=leaves(back)
    assert back.pack()==out and len(out)==len(raw) and m.crc32_raw(out)==0
    assert new=={**old,'BF547':bytes(h),key:bytes(l)}
    assert not m.check_l1_targets(old,new) and not m.check_limits(back)[1]
    assert all(old[k]==new[k] for k in old if k.startswith('LUTS/CCD') or k in ['BODY','RULES','FPGA','BF561'])
    assert all(blob[64:-4] not in l for blob in vm.BANK.values())
    print(sha(out),len(out),len(code),entries,flush=True)
    return out

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Use normal Python with assertions enabled')
    sys.path.insert(0,str(HERE.parent/'sd05'))
    import sd_vm as vm, m9fw
    from bfasm import Asm
    out=build(Path(sys.argv[1]).read_bytes(),m9fw)
    Path(sys.argv[2]).mkdir(exist_ok=True)
    (Path(sys.argv[2])/NAME).write_bytes(out)
