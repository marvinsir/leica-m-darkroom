# M9 / M-E Typ 220 — firmware memory budget

The pinned upstream bases are Leica stock 1.216 and LiJianle v1.4 (step 141).
The table below is candidate 0.2, measured on unpacked sections, not just the
UPD container. Limits come from upstream's verified flash and RAM layout
([m9fw.py](https://github.com/LiJianle/leica-m9/blob/647619d617c79f3dab7c5895c4c6dabad3b47cac/tools/m9fw.py)
and [safety checklist](https://github.com/LiJianle/leica-m9/blob/647619d617c79f3dab7c5895c4c6dabad3b47cac/docs/safety-checklist.md)).
These are model-specific reverse-engineered limits, not manufacturer guarantees.

| Area | Used (bytes) | Limit (bytes) | Headroom (bytes) |
| --- | ---: | ---: | ---: |
| FPGA flash | 150,176 | 262,144 | 111,968 |
| BF561 flash | 294,592 | 524,288 | 229,696 |
| GUI flash | 3,657,688 | 5,242,880 | 1,585,192 |
| LUTS flash | 4,366,944 | 5,242,880 | 875,936 |
| BODY flash | 143,418 | 262,144 | 118,726 |
| FONT1 + FONT2 + TRANS boot RAM, aligned | 3,388,416 | 3,401,984 (grain/date working-area boundary) | 13,568 |
| PROCESS archive, decomposed image pipeline RAM | 4,193,892 | 4,194,304 | **412** |

UPD container: **9,555,428 bytes**, exactly the same as 0.1.
No section length or flash partition occupancy increased. The fact that
there is flash headroom must not be mistaken for available runtime RAM.

A native 33³ RGB8 cube takes 107,811 bytes and a 17³ RGB8 cube 14,739 bytes,
both larger than the 412 bytes remaining. Eight 33³ cubes alone take
862,488 bytes, even before any metadata, buffering or additional code.

Stage 0.2 replaces slot 5 within preallocated storage: 2 × 36 bytes of
matrix pairs; 2 × 2,048-byte tone tables; one 6,084-byte packed 9×13×13
YCbCr residual (10,252 bytes total) and 41 pre-existing BF547 data bytes
(two 18-byte preview matrices and five bytes of label storage). No new
storage is allocated. The 5207 menu entry is repurposed as CCD, with the
original stored value 5; Disabled and 800T remain unchanged. The old 5207
look is not present in this candidate.

**Hard gates**: fixed output size, fixed section sizes, pinned base digest,
explicit data-range allowlist, intact CCD/dual-output correction, packed
table word masks, L1 entry references, image archive limit and GUI RAM
limit. Do not add image-processing buffers or reclaim adjacent tables
without disassembly, memory/lifetime analysis and regression tests.
Candidate 0.2 does not change any instruction or the flash updater.

For more looks, prioritize reusing existing slots only after verifying
their pointer tables, menu/settings mappings, overlaps and preview path.
A separate per-look test firmware is a lower-risk alternative to enlarging
the PROCESS archive. SD-card dynamic LUT loading is a separate engineering
project, not supported here. No physical camera validation yet.
