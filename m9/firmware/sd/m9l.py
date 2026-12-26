#!/usr/bin/env python3
"""M9L v1 reference serializer and validator (host, not installed in camera).
A fixed-neutral post-tone JPEG residual, no code, matrices, or raw parameters.
"""
import argparse
import re
import struct
import zlib
from pathlib import Path

MAGIC = b"M9L1"
VERSION = 1
HEADER_BYTES = 64
NODES = 9 * 13 * 13
PAYLOAD_BYTES = NODES * 4
FILE_BYTES = HEADER_BYTES + PAYLOAD_BYTES + 4
READ_LIMIT = FILE_BYTES + 1
PROFILE, LAYOUT = 1, 1
MASK = (63 << 22) | (127 << 11) | 127
HEADER = struct.Struct("<4s7I32s")
assert HEADER.size == HEADER_BYTES
NAME = re.compile(rb"[A-Za-z0-9][A-Za-z0-9 _+.-]{0,30}\Z")

def raw_crc(data):
    """Same reflected CRC-32 (init zero, no final XOR) as upstream m9fw."""
    return (~zlib.crc32(data, 0xffffffff)) & 0xffffffff

def check_payload(payload):
    if len(payload) != PAYLOAD_BYTES:
        raise ValueError("payload length")
    if any(v & ~MASK for (v,) in struct.iter_unpack("<I", payload)):
        raise ValueError("reserved word bits")

def pack(name, payload):
    try:
        title = name.encode("ascii")
    except UnicodeEncodeError as e:
        raise ValueError("ASCII name required") from e
    if NAME.fullmatch(title) is None:
        raise ValueError("invalid name")
    check_payload(payload)
    h = HEADER.pack(MAGIC, VERSION, HEADER_BYTES, PAYLOAD_BYTES, PROFILE, LAYOUT, 0, 0, title.ljust(32, b"\0"))
    frame = h + payload
    blob = frame + struct.pack("<I", raw_crc(frame))
    assert len(blob) == FILE_BYTES and raw_crc(blob) == 0
    return blob

def unpack(blob):
    if len(blob) != FILE_BYTES:
        raise ValueError("file length")
    fields = HEADER.unpack_from(blob)
    if fields[:8] != (MAGIC, VERSION, HEADER_BYTES, PAYLOAD_BYTES, PROFILE, LAYOUT, 0, 0):
        raise ValueError("header incompatibility")
    title, _, padding = fields[8].partition(b"\0")
    if len(title) == 32 or any(padding) or NAME.fullmatch(title) is None:
        raise ValueError("invalid name or padding")
    if raw_crc(blob) != 0:
        raise ValueError("CRC")
    payload = blob[HEADER_BYTES:HEADER_BYTES + PAYLOAD_BYTES]
    check_payload(payload)
    return title.decode("ascii"), payload

def read_file(path):
    with Path(path).open("rb") as f:
        blob = f.read(READ_LIMIT)  # bounded; oversized files rejected
    return unpack(blob)

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("file", type=Path)
    a = p.parse_args()
    name, payload = read_file(a.file)
    print(f"PASS: {name}; {FILE_BYTES} bytes, residual {len(payload)} bytes")
if __name__ == "__main__":
    main()
