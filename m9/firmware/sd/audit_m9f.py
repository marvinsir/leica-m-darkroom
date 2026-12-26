"""Offline comparison of the public FS01 reference and eight pinned FILM samples.
Format credit: ZexinLiu725/leica-m9-film, see ZexinLiu725-MIT.txt.
No conversion, execution of external Python, or distribution of film profiles.
"""
import argparse
from pathlib import Path
import json
import hashlib
import struct

REFERENCE = '2cc72de6cffc03d4439bed6b68ca38f4c7d09220'
LENGTH = 40 + 27**3 * 3 + 256

def inspect(data):
    if len(data)!=LENGTH:
        raise ValueError('size')
    ident,mode,field,s1,s2=struct.unpack_from('<4sI24sII',data)
    if ident!=b'FS01' or mode not in (1,2):
        raise ValueError('header')
    label,sep,pad=field.partition(b'\0')
    if not sep or any(pad) or not label.decode('utf8').isprintable() or not label:
        raise ValueError('label')
    accum=total=0
    for word, in struct.iter_unpack('<I',data[:32]+bytes(8)+data[40:]+bytes(3)):
        accum=(accum+word)&0xffffffff
        total=(total+accum)&0xffffffff
    if (accum,total)!=(s1,s2):
        raise ValueError('check words')
    tail=data[-256:]
    allowed=max(tail)<=127 and (mode==1 or not any(tail))
    return dict(name=label.decode(),mode=mode,bytes=len(data),sha256=hashlib.sha256(data).hexdigest(),
                check_words='pass',nonzero_tail=[[i,v] for i,v in enumerate(tail) if v],
                public_decoder='pass' if allowed else 'unsupported profile')

def audit(root):
    reports={}
    for f in sorted(root.glob('*.M9F')):
        with f.open('rb') as src:
            b=src.read(LENGTH+1)
        reports[f.name]=inspect(b)
        for bad in (b[:-1],b+b'x',b[:1024]+bytes([b[1024]^1])+b[1025:]):
            try: inspect(bad)
            except ValueError: continue
            raise AssertionError('accepted modified input')
    return {'reference':REFERENCE,'profiles':reports}

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('film_directory',type=Path)
    p.add_argument('--verify',action='store_true')
    a=p.parse_args()
    result=audit(a.film_directory)
    if a.verify:
        if result!=json.loads(Path(__file__).with_name('fs01-results.json').read_text()):
            raise SystemExit('Different profile bank or unexpected results')
        print('PASS pinned bank: 8 reports, 24 malformed inputs rejected')
    else:
        print(json.dumps(result,indent=2))
