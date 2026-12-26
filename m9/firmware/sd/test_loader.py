"""Deterministic card / shutter interleavings. No camera or external media required."""
import io
from pathlib import Path
from loader_model import Look, Loader

files={f.name:f.read_bytes() for f in (Path(__file__).parent/'bank').glob('*.M9L')}
def get(name):return io.BytesIO(files[name])
def read(name):
    with get(name) as f: return Look.read(f)
def fail(name):raise MemoryError
def gone(name):raise OSError
def drain(job,look):
    assert l.finish(job,'thumbnail')==look
    assert l.finish(job,'jpeg')==look

default=read('CCD.M9L')
target=read('TOKYO.M9L')
l=Loader(default)
assert l.mount([],get) and not l.catalog
assert l.mount(files,fail) and not l.catalog
assert l.mount(files,gone) and not l.catalog
names=list(files)+['bad.M9L','../X.M9L','ABC.M9F','TOOLONG99.M9L','CCD.M9L']
assert l.mount(names,get) and len(l.catalog)==8
assert l.select(target.key,get)=='loaded'
for opener in [fail,gone,lambda n:io.BytesIO(files[n][:-1]),lambda n:io.BytesIO(files[n]+b'x')]:
    assert l.select(default.key,opener)=='invalid' and l.active==target
assert l.select(default.key,lambda n:get('TOKYO.M9L'))=='changed'
assert l.active==target
jobs=[l.begin() for _ in range(5)]
assert l.select(default.key,get)=='busy'
assert l.finish(jobs[0],'jpeg')==target
l.eject()
assert l.active==default
assert l.finish(jobs[0],'thumbnail')==target
for job in jobs[1:]:drain(job,target)
assert l.select(target.key,get)=='missing'
assert l.mount(reversed(names),get)
assert l.select(target.key,get)=='loaded'
for s,mono in [('800T',False),('Disabled',False),('CCD',True)]:
    drain(l.begin(s,mono),None)
def shutter(name):
    jobs.append(l.begin())
    return get(name)
assert l.select(default.key,shutter)=='busy'
drain(jobs[-1],target)
def eject(name):
    l.eject()
    return get(name)
assert l.select(target.key,eject)=='changed' and l.active==default
assert not l.mount(['CCD.M9L'],eject) and not l.catalog
assert l.mount(['ignored']*128+names,get) and not l.catalog
assert l.mount(names,get)
for entry in l.catalog:
    assert l.select(entry.key,get)=='loaded'
    drain(l.begin(),read(entry.filename))
print('PASS host: 8 files, immutable burst, matching JPEG/thumbnail, busy/eject races, failed reads, bypass and fallback')
