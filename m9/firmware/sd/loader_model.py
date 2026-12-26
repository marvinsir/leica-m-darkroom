"""Host reference for SD look selection. A frame holds both output paths until drain.
No BF547 hooks. The host lock models a gate that still needs proving on the camera.
"""
from dataclasses import dataclass
from threading import Lock
import hashlib
import re
import m9l

SHORT=re.compile(r'[A-Z0-9_]{1,8}\.M9L',re.ASCII)
LIMIT=16

@dataclass(frozen=True)
class Look:
    title: str
    payload: bytes
    key: bytes

    @staticmethod
    def read(stream):
        blob=stream.read(m9l.READ_LIMIT)
        if len(blob)!=m9l.FILE_BYTES or stream.read(1)!=b'':
            raise ValueError('incomplete or overlong')
        title,payload=m9l.unpack(blob)
        return Look(title,payload,hashlib.sha256(blob).digest())

@dataclass(frozen=True)
class Entry:
    filename: str
    title: str
    key: bytes

class Loader:
    def __init__(self,builtin):
        self.default=self.active=builtin
        self.lock=Lock()
        self.generation=0
        self.catalog=()
        self.jobs={}
        self.serial=0

    def eject(self):
        with self.lock:
            self.generation+=1
            self.catalog=()
            self.active=self.default
            # In-flight jobs continue to own their immutable look.
            return self.generation

    def mount(self,files,opener):
        generation=self.eject()
        items=[]
        seen=set()
        for count,filename in enumerate(files):
            if count>=128 or len(items)>=LIMIT: break
            if not SHORT.fullmatch(filename): continue
            try:
                with opener(filename) as f: look=Look.read(f)
            except (OSError,ValueError,MemoryError):
                continue
            if look.key not in seen:
                items.append(Entry(filename,look.title,look.key))
                seen.add(look.key)
        with self.lock:
            if self.generation!=generation: return False
            self.catalog=tuple(sorted(items,key=lambda x:x.filename))
            return True

    def select(self,key,opener):
        with self.lock:
            if self.jobs: return 'busy'
            entry=next((e for e in self.catalog if e.key==key),None)
            if entry is None: return 'missing'
            epoch=self.generation
        try:
            with opener(entry.filename) as f: look=Look.read(f)
        except (OSError,MemoryError,ValueError):
            return 'invalid'
        with self.lock:
            if self.generation!=epoch or look.key!=key: return 'changed'
            if self.jobs: return 'busy'
            self.active=look
            return 'loaded'

    def begin(self,style='CCD',mono=False):
        with self.lock:
            self.serial+=1
            self.jobs[self.serial]=(self.active if style=='CCD' and not mono else None,{'jpeg','thumbnail'})
            return self.serial

    def finish(self,serial,output):
        with self.lock:
            look,remaining=self.jobs[serial]
            remaining.remove(output)
            if not remaining: del self.jobs[serial]
            return look
