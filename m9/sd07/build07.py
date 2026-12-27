"""M9 SD-only 0.7. Reuse the neutral 0.6 image-chip tables. No new partitions."""
import sys, struct, hashlib
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path[:0]=[str(HERE.parent/x) for x in ('sd05','sd06')]
import sd_vm as vm, m9fw
from bfasm import Asm
from build06 import STATE, BASE, AUX, MOUNT, sha
EXPECTED='6811ff4927cdfe4c88660173bdfab7794da29fe0bcb28e632fd881be13b4f1a5'
NAME='M9-3_007.UPD'
BANKNAME='M9BANK.M9B'
BANK=b''.join(vm.BANK.values())
SLOT=6152
MENU=0xe250c
VALID=0x6d318
CHECK=MOUNT+190
STRINGS=0x4a8e4
LOOK=0xc0a6c
assert len(BANK)==7*SLOT==43064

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
    a.li('R0',len(BANK)+1)
    a.call(0xc5540)
    a.mov('P4','R0')
    a.cmp('R0','==',0)
    a.if_cc('close')
    a.mov('R0','R7')
    a.mov('R1','P4')
    a.li('R2',len(BANK)+1)
    a.call(0xa81cc)
    a.mov('R5','R0')
    a.label('close')
    a.mov('R0','R7')
    a.call(0xa7a0c)
    a.mov('R0','P4')
    a.cmp('R0','==',0)
    a.if_cc('done')
    a.li('R1',len(BANK))
    a.cmp('R5','==','R1')
    a.if_cc('free',neg=True)
    a.call(CHECK)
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
    a.data(b'\\M9BANK.M9B\0')
    a.label('mode')
    a.data(b'rb\0')
    return bytes(a.assemble())

def check():
    # P4 must be restored even on rejection (free takes the original pointer).
    a=Asm(CHECK)
    a.push(4,3);a.link(12)
    a.mov('R6','P4');a.li('R5',7)
    a.label('loop')
    a.call(VALID)
    a.cmp('R0','==',0);a.if_cc('end')
    a.cmp('R1','==','R5');a.if_cc('bad',neg=True)
    a.add7('R5',-1);a.cmp('R5','==',0);a.if_cc('ok')
    a.li('R1',SLOT-64);a.add('R0','R0','R1');a.mov('P4','R0')
    a.jump_s('loop')
    a.label('bad');a.li('R0',0);a.jump_s('end')
    a.label('ok');a.mov('R0','R6');a.add7('R0',32);a.add7('R0',32)
    a.label('end');a.mov('P4','R6');a.unlink();a.pop(4,3);a.rts()
    return a.assemble()

def gates():
    # Preserve the detach code at AUX. R0 = selected look sampled just once.
    a=Asm(AUX+28)
    a.li('P0',STATE);a.ld32('R0','P0',4)
    a.cmp('R0','==',0);a.if_cc('off')
    a.li('P0',LOOK);a.ld32('R0','P0')
    a.add7('R0',-1);a.cmp('R0','<u',7);a.if_cc('off',neg=True)
    # Use two matrix rows (13,17) and four pairs of tone rows (60-67).
    a.li('R1',13);a.cmp('R0','<u',4);a.if_cc('low')
    a.add7('R0',-4);a.li('R1',17)
    a.label('low')
    a.stb('P5',0x137,'R1');a.add7('R0',1)
    a.jump_l(0x2db3e) # mono check and family/space corrections
    a.label('off');a.jump_l(0x2db62)
    a.label('decode')
    # P1 holds the group, R1 = contrast. Invert the stock builder.
    a.ldb('R0','P0',0x13a)
    a.cmp('R0','==',0);a.if_cc('srgb');a.add7('R1',5)
    a.label('srgb')
    a.ldb('R0','P0',0x135)
    a.cmp('R0','==',1);a.if_cc('f0',neg=True);a.add7('R1',9)
    a.label('f0')
    a.add7('R1',-60);a.lsr('R1',1)
    a.mov('R0','P1');a.add('R0','R0','R1')
    a.cmp('R0','<u',7);a.if_cc('inbank')
    a.li('R0',0);a.rts()
    a.label('inbank');a.lo('R1',SLOT) ;a.mul('R0','R1') # R1 high word was zero
    a.jump_l(0x47670)
    b=a.assemble()
    labels=a.labels
    a=Asm(0x47670)
    a.li('P0',STATE);a.ld32('R1','P0')
    a.cmp('R1','==',0);a.if_cc('no')
    a.add('R0','R0','R1');a.rts()
    a.label('no');a.li('R0',0);a.rts()
    return b,labels,a.assemble()

def decode(dest):
    a=Asm(0x4a924)
    a.add7('R0',-13)
    a.cmp('R0','==',0);a.if_cc('ok')
    a.li('R1',4);a.cmp('R0','==','R1');a.if_cc('no',neg=True)
    a.label('ok');a.mov('P1','R0')
    a.ldb('R1','P0',0x136,signed=True)
    a.jump_l(dest)
    a.label('no');a.li('R0',0);a.rts()
    return a.assemble()

def build(raw):
    assert __debug__ and sha(raw)==EXPECTED
    fw=m9fw.Firmware(raw)
    def leaves(f):return {k:n.data for k,n in m9fw.walk(f.tree) if not n.is_dir}
    old=leaves(fw)
    h=bytearray(old['BF547'])
    spans=[]
    def put(x,b,n=None):
        n=n or len(b)
        assert len(b)<=n and all(x+n<=s or x>=s+k for s,k in spans),(hex(x),len(b),n)
        spans.append((x,n))
        h[x-BASE:x-BASE+n]=bytes(b).ljust(n,b'\0')
    codes=b''
    menu=h[VALID-BASE:VALID-BASE+20] # existing Off
    for i,item in enumerate(vm.CATALOG.values(),1):
        menu+=struct.pack('<5I',STRINGS+len(codes),i,0,256,0)
        codes+=item['code'].encode('ascii')+b'\0'
    put(STRINGS,codes,36)
    put(MENU,menu+bytes(20),180)
    for loc in (0x4248c,0x5afa0,0xd24fc):
        assert struct.unpack_from('<I',h,loc-BASE)[0]==VALID
        put(loc,struct.pack('<I',MENU))
    # Retain existing three bits in both live settings and user profiles.
    # Skip old alias mapping and 0..5 clamp, preserve grain and date masks.
    a=Asm(0x4766c);a.jump_l(0xc17fa);put(a.org,a.assemble())
    # Keep the exact 0.6 format checks, with catalogue and code relocated.
    vm.TABLE=VALID;vm.STRINGS=MENU+180
    ctrl=old["BF547"][MENU+136-BASE:MENU+204-BASE]+vm.match_footer()
    assert ctrl[40:68]==b''.join(vm.CRCS)
    put(MENU+180,ctrl,116)
    put(VALID,vm.validator(),136)
    # Film dispatch previously accepted 0..5. Keep the existing bounds
    # on the other two rows (grain 4 choices, date 6).
    a=Asm(0x60ddc)
    a.li('R0',8);a.cmp('R3','==',0);a.jump_l(VALID+136)
    put(a.org,a.assemble(),8)
    a=Asm(VALID+136)
    a.if_cc('bound')
    a.add('R0','R3','R3');a.add7('R0',2)
    a.label('bound');a.jump_l(0x60de4)
    put(a.org,a.assemble(),12)
    put(MOUNT,loader(),190)
    put(CHECK,check(),66)
    b,labels,tail=gates()
    put(0x47670,tail,24)
    assert AUX+28==0xb8414
    put(AUX+28,b,106)
    put(0x4a924,decode(labels['decode']),28)
    a=Asm(0x2db72)
    a.ldb('R1','P5',0x136,signed=True);a.add7('R1',-45)
    a.cmp('R1','<',0);a.if_cc('normal')
    a.ldb('R0','P5',0x137);a.label('normal');a.rts()
    put(a.org,a.assemble(),16)
    put(h.index(b'Unofficial 0.6\0')+BASE,b'Unofficial 0.7\0')
    assert len(h)==len(old['BF547'])
    m9fw.find(fw.tree,'BF547').data=bytes(h)
    out=fw.pack();back=m9fw.Firmware(out);new=leaves(back)
    assert back.pack()==out and len(out)==len(raw) and m9fw.crc32_raw(out)==0
    assert new=={**old,'BF547':bytes(h)}
    assert not m9fw.check_l1_targets(old,new) and not m9fw.check_limits(back)[1]
    print(sha(out),len(out),sha(BANK),len(BANK))
    return out

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    out=build(Path(sys.argv[1]).read_bytes())
    dest=Path(sys.argv[2]);dest.mkdir(exist_ok=True)
    (dest/NAME).write_bytes(out)
    (dest/BANKNAME).write_bytes(BANK)
