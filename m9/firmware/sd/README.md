**[0.6 SD-only test · 7 external looks · simulator verified only](../../sd06/)**

**[0.3 · Marvin About screen and SD-card simulation results](../ABOUT-SD.md)**

Experimental for M9 and M-E (Typ 220). No hardware verification. The SD experiments are separate from the 0.3 firmware.

---

# SD-card look loader — stage 1 (research; not installed in camera)

This directory contains an offline converter and a strict reference parser for **M9L1**,
a bounded, fixed-neutral, JPEG correction-only format for M9 and M-E CCD Typ 220.
It deliberately does not carry an arbitrary 33³ cube, executable code, matrices,
tone curves, CCD data, flash offsets or a firmware image. Candidates 0.2 and 0.3 cannot read these files. For a later SD-only test with a restricted set of seven files, see [0.6](../../sd06/).

## Why start with a residual-only format

Stage 141 and candidate 0.2 already have a 9×13×13 YCbCr correction operation
on BF547 both for JPEG encoding and the thumbnail. The BF561 fixes matrix
and tone parameters as a separate stage. Candidate 0.2's slot 5 uses neutral
matrices and tone tables. The residual is 1,521 packed u32 nodes, 6,084 bytes;
it can be changed without changing the BF561 matrices or uploading a new
4 MiB archive. This is an engineering hypothesis for the loader, not evidence
that a camera can currently load it. Existing PROCESS data has just **412 bytes**
of space; the loader must never expand its archive or the camera flash layout.

A resident external table in **BF547 heap** avoids writing the processing
archive and sensor calibration. Prove this heap independently: a single
6,153-byte read allocation is proposed (includes one extra byte to reject
oversize files; allocator overhead additional). Failing allocation must fall
back. No use of the 13,568-byte GUI/grain RAM margin. Keep the validated allocation
immutable until power-off. A possible alternative is a one-time, validated
in-place replacement of an already allocated BF547 residual slot before any shot
can start, if writable memory and queue timing are proven. This would need a
temporary buffer but no resident extra buffer. Neither choice adds bytes to PROCESS.

## Format (exactly 6,152 bytes, little endian)

| Offset | Bytes | Meaning |
|---:|---:|---|
| 0 | 4 | ASCII M9L1 |
| 4 | 4 | format version = 1 |
| 8 | 4 | header size = 64 |
| 12 | 4 | payload size = 6084 |
| 16 | 4 | base profile = 1, fixed neutral candidate-0.2 slot-5 matrices/tones |
| 20 | 4 | layout = 1, upstream packed YCbCr 9×13×13 |
| 24 | 4 | flags = 0 |
| 28 | 4 | reserved = 0 |
| 32 | 32 | ASCII name of 1–31 characters, NUL terminated and zero padded |
| 64 | 6084 | nodes, existing upstream field format |
| 6148 | 4 | reflected CRC32, init 0, no final XOR (entire file CRC == 0) |

Name first character alphanumeric; subsequent characters alphanumeric, space,
underscore, plus, hyphen, period only. The name is a display label, not a path.
Exactly 1,521 u32 words; only bits 22–27 (Y+32), 11–17 (Cb+64) and 0–6 (Cr+64)
may be set. Reject everything else including header/reserved bits, wrong base
profile, length mismatch, overlong files, invalid name/encoding, bad CRC. Read
a maximum of 6,153 bytes. CRC is an integrity check, not authentication.
No file-supplied address or code execution. Reference C validator never
allocates, writes file data, or returns an offset on error.

## Source review and the integration boundary

Pinned upstream commit 647619d617c79f3dab7c5895c4c6dabad3b47cac, MIT.
Thanks to LiJianle and contributors, especially for:

- [cmode89.py](https://github.com/LiJianle/leica-m9/blob/647619d617c79f3dab7c5895c4c6dabad3b47cac/tools/cmode89.py)
  and [swprof118.py](https://github.com/LiJianle/leica-m9/blob/647619d617c79f3dab7c5895c4c6dabad3b47cac/tools/swprof118.py):
  card-mount chain 0x38a76 (stage 141 cs_mount at 0x395c0, cs_read
  at 0x47484), file open/read/close (0xa7c8c, 0xa81cc, 0xa7a0c).
  Upstream FREAD passes R0 handle, R1 buffer, R2 byte count. It reads
  CMODE.BIN on card mount. This proves a reference file-read path, NOT that
  the thread is a safe point for colour-table publication.
- [lookfix.py](https://github.com/LiJianle/leica-m9/blob/647619d617c79f3dab7c5895c4c6dabad3b47cac/tools/lookfix.py):
  cc_open and lt_new obtain slot correction via cc_off; cc_tab and
  lt_tab retain the table pointers for their respective processing paths.
  At stage 141, cc_place table at 0x4a940 points to slot 5 at file offset
  0x878c0; shot saturation 17 identifies slot 5, but contrast and mono checks
  must still be preserved. cc_place contains archive-relative offsets,
  not absolute pointers. Do not store a raw heap pointer there. A separate
  conditional selection in both pointer-setting paths is the safer hypothesis,
  provided it preserves all registers, checks valid base profile and existing
  conditions, and refers to the same immutable table for the whole shot.
- [BF561 map](https://github.com/LiJianle/leica-m9/blob/647619d617c79f3dab7c5895c4c6dabad3b47cac/docs/bf561-map.md):
  PROCESS transfer at startup, index 1. M9L1 does not replace BF561 tables.
  A future variable-matrix/tone format would require additional synchronization
  and might need restart or reinitialization.

### Gate sequence before integrating a flashable loader

1. Read-only boot proof with a fixed root file M9LOOK.M9L (8.3 name).
   Keep SD update handling intact. Trace cold boot to prove card-mount, heap,
   LUT initialization, and shot-enable ordering; do not publish a pointer
   solely because a card-mount event fired. No hot swap, no card writing.
2. Use the bounded reader and validator; if missing, malformed, too long,
   unreadable, incompatible or allocation failure: keep built-in CCD Classic
   in prototype slot 5. Only publish a wholly validated table before any shot
   can start. Pointer lifetime covers queued JPEG and thumbnail jobs; never
   mutate/free it on card removal. On reboot use current card or default.
   If safe ordering cannot be confirmed, defer until the next cold boot.
3. Simulated file read from a FAT image; test no card, corrupt files, short
   reads, large files, allocation failure, card removal, burst, mono, DNG,
   thumbnail and JPEG consistency; compare Disabled and 800T bit-for-bit.
   Audit flash sizes, new code regions, call targets, registers, stack,
   and full upgrade/rollback. Real CCD/M-E validation follows.
4. Preserve original 5207 and 800T in the eventual product by re-enabling a
   dormant slot (1, 3, or 4) for custom neutral+residual. Upstream migrated
   their old stored values to 5207/800T (stage 73/80). Must restore menu and
   persistence mappings selectively rather than simply adding an entry.
   Prototype slot 5 is temporary; this is not yet implemented.
5. Add fixed numbered filenames and menu selection only after the single-file
   test. File enumeration, active-name rendering, FAT name handling, queue
   synchronization and hot switching are additional research, not shipped.

## Host tools and sample bank

    python m9/firmware/sd/m9l.py m9/firmware/sd/bank/CCD.M9L
    python m9/firmware/sd/test_m9l.py
    python m9/firmware/sd/convert_cube.py MyLook.cube --name MyLook --out MYLOOK.M9L
    OPENBLAS_NUM_THREADS=1 python m9/firmware/sd/export_bank.py M-Private-Darkroom-1.6.0-source.zip --out m9/firmware/sd/bank

The host converter accepts normalized 3D-only .cube grids 2–65, validates input
domain, numerical range and count, approximates it using the actual upstream
fixed-point interpolation model and rejects poor approximations by default.
The exporter is pinned to the owned Darkroom 1.6.0 source archive. All eight
files are 6,152 bytes. Seven achieve synthetic uniform per-channel MAE below
1 code and P95 <=3; Silver Gelatin needs a dedicated monochrome route (MAE
5.51, P95 33, max 107). Its file is a research sample only, marked in manifest;
do not treat it as a faithful monochrome implementation. JPEG chroma averaging
and actual sensor response require separate tests.

All eight together consume 49,216 bytes on an SD card (excluding filesystem
overhead), but camera RAM must not scale with number of files. Fixed-neutral
approximation is sRGB-referred, AdobeRGB is not calibrated. 6,739 C/Python host
cases passed, covering bounded reads, all single-byte-position bit corruptions,
malformed headers with valid recalculated CRC, malformed words, and fallback.
No physical test or installed Blackfin loader yet. The existing 0.2 UPD itself is not
modified by this research.
