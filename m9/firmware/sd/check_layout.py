"""Compare the pinned M9-Film VM ranges to actual step-141 patch records.
Offline only. No reference Python is executed. Intervals are half-open.
"""
import argparse
import ast
import hashlib
import json
from pathlib import Path

def pinned(path, digest):
    raw = path.read_bytes()
    if hashlib.sha256(raw).hexdigest() != digest:
        raise ValueError('unexpected reference version: '+str(path))
    return raw.decode('utf-8')

def compare(vm, manifest):
    text = pinned(vm, 'e4379ea7642d686ceabab8f5e5d7bb5d7bef3828c3ce486870961eb62f0f232b')
    patches = json.loads(pinned(manifest, '6e30e371ecdc5303d9c77f774e1f622d45e86cb899d41d9a8691fa21c01ca049'))['patches']
    wanted = {'REG_DATA','REG_PATCH','REG_READ','REG_SCAN','REG_SET','CONFIRM','ARCHIVE_SIZE'}
    fields = {}
    for item in ast.parse(text).body:
        if isinstance(item,ast.Assign) and len(item.targets)==1:
            name = getattr(item.targets[0],'id',None)
            if name in wanted:
                fields[name] = ast.literal_eval(item.value)
    if set(fields)!=wanted:
        raise ValueError('missing range')
    archive = fields.pop('ARCHIVE_SIZE')
    conflicts = {}
    for name,(lo,hi) in sorted(fields.items()):
        overlap = set()
        for patch in patches:
            if patch['file']!='BF547': continue
            addr = int(patch['addr'],0)
            data = bytes.fromhex(patch['new'])
            overlap.update(range(max(addr,lo), min(addr+len(data),hi)))
        conflicts[name] = dict(reference_span=hi-lo, covered_by_step141_patches=len(overlap))
    report = dict(reference_archive=archive, candidate_archive=4193892, ranges=conflicts)
    if not all(v['covered_by_step141_patches']>0 for v in conflicts.values()):
        raise ValueError('review changed coverage')
    return report

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('vm', type=Path)
    parser.add_argument('manifest', type=Path)
    args=parser.parse_args()
    print(json.dumps(compare(args.vm,args.manifest),indent=2))
