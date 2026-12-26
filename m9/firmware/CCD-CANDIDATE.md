# Hardware research candidate 0.2 — CCD Classic

**Experimental. Do not flash until the simulator and hardware checks are complete.**
For a Leica M9 / M-E CCD Typ 220 only; never Typ 240 or M Monochrom.
This is a separate candidate with a real UPD container; candidate 0.1 remains
available as the GUI-only comparison. The menu label is CCD, replacing 5207
(value 5); Disabled and 800T remain. The long title CCD Classic is used in
the project documentation because the existing label storage has five bytes.

Based on candidate 0.1 and upstream v1.4 step 141, based on stock 1.216.
The colour fit uses the original project's CCD Classic 33³ sRGB LUT and
the existing post-tone YCbCr correction stage described in LiJianle's
[lookfix.py](https://github.com/LiJianle/leica-m9/blob/647619d617c79f3dab7c5895c4c6dabad3b47cac/tools/lookfix.py).
It fits a **6,084-byte** 9×13×13 table in the actual upstream packed
u32 representation; no 33³ cube is embedded. Candidate selects the stock
standard sRGB and Adobe RGB matrix pairs and sRGB normal/PULL 80 tone
tables as the neutral starting point; the upstream film-mode highlight
fold and JPEG encoder path stay in place. Thumbnail mean matrices are
updated for the replaced look. No new BF547 instructions, no BF561 changes,
no new buffers, no CCD calibration, BODY, FPGA, RULES or GUI changes
relative to 0.1. The film-look neutral reference is not guaranteed identical
to stock neutral JPEG processing. Adobe RGB appearance is not calibrated.

Host verification against upstream numerical models matched 100,256
RGB8 thumbnail samples and 614,400 combined JPEG luma/chroma samples
exactly. Uniform held-out RGB8 mean absolute channel error against
the original CCD Classic LUT is 0.792 code values (P95 2, maximum 13).
This evaluates synthetic post-tone samples only, not camera pixels.
JPEG block averages, sensor RGB, actual white balance, and highlight
processing still require real paired DNG+JPEG shots.

| Item | Value |
| --- | --- |
| File | M9-3_002.UPD |
| Bytes | 9,555,428 |
| SHA-256 | 4aa02493dd4550f95f1efd594f639d2d3ecab8e170092b11f347657cec341599 |
| PROCESS RAM headroom | 412 bytes; no growth |
| GUI RAM headroom | 13,568 bytes; no growth |
| Changed BF547 bytes | 40, entirely in existing label and matrix data |
| Changed LUTS file bytes | 9,685 |
| Physical verification | pending |

[Memory budget](MEMORY-BUDGET.md) · [Numerical fit report](ccd-classic-residual-report.json)

## Reproduce

Use the exact 0.1 UPD, upstream v1.4 pinned commit
647619d617c79f3dab7c5895c4c6dabad3b47cac, official stock 1.216,
and the independently owned Darkroom 1.6.0 source archive.

```sh
python -m pip install numpy scipy fonttools
python m9/firmware/fit_camera_residual.py M-Private-Darkroom-1.6.0-source.zip --out research-ccd
python m9/firmware/check_camera_residual.py upstream/tools/lookfix.py m9/firmware/ccd-classic-residual.bin
python m9/firmware/build_ccd_candidate.py --tools upstream/tools --base M9-3_001.UPD --stock m9-1_216.upd --residual m9/firmware/ccd-classic-residual.bin --out candidate-ccd
python upstream/tools/m9fw.py verify candidate-ccd/M9-3_002.UPD
```

The fitting script is reproducible with NumPy 2.3.5 / SciPy 1.17.0;
the builder consumes a digest-pinned original project residual table so
small differences in numerical solvers cannot silently change the UPD.
The official stock comparison and all bounds checks should be run by CI.

Acknowledgements: LiJianle and contributors, upstream firmware research,
MIT; Sora Sagano, F5.6 OFL; Leica firmware/trademarks remain their owners'.
Independent research, not affiliated with Leica Camera AG.

## Independent build verification

[Successful stock comparison and exact build](https://github.com/marvinsir/leica-m-darkroom/actions/runs/51994401415) ·
[Experimental 0.2 artifact](https://github.com/marvinsir/leica-m-darkroom/actions/runs/51994401415/artifacts/17929319370)
(seven-day retention).
CI rebuilt the GUI base and candidate, confirmed the SHA-256, stock protected
data, L1 reference safety checks, PROCESS margin, and model arithmetic.
[Actual Blackfin encoder and dual-output tests](https://github.com/marvinsir/leica-m-darkroom/actions/runs/51994803875)
passed after correcting the Linux cross-objdump path. All 30 sensor-correction
tables matched stock; Disabled and 800T JPEGs were byte-identical to 0.1;
CCD JPEGs matched the model in both colour-space modes.
[Targeted upgrade and rollback](https://github.com/marvinsir/leica-m-darkroom/actions/runs/51994747799)
also passed, including 17 Chinese UI screenshots, 0.1→0.2→stock 1.216,
all updated partitions matched, and MENU opened after each flash.
The full upstream suite and physical camera tests remain pending.
