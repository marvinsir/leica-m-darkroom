**[0.3 · Marvin About screen and SD-card simulation results](ABOUT-SD.md)**

Experimental for M9 and M-E (Typ 220). No hardware verification. The SD experiments are separate from the 0.3 firmware.

---

# Hardware-test candidate 0.1
**Experimental build for Leica M9 and M-E (Typ 220). No physical camera validation.**

Based on LiJianle's 2026-12-27 v1.4 revision (step 141, commit [647619d](https://github.com/LiJianle/leica-m9/tree/647619d617c79f3dab7c5895c4c6dabad3b47cac)). Upstream reported successful use of earlier revisions on M9 and user reports on M-E; this does not establish that this candidate works on either body. New changes are limited to standard F5.6 Latin glyph rasters in the existing font rectangles and selected translations that fit the existing glyphs and width constraints. No changes to BF547, BF561, BODY, FPGA, RULES, CCD, LUTS or calibration tables compared to upstream. The specialized INFO / DELETE glyphs and all in-camera colour looks remain upstream. The eight original desktop LUTs require a separate camera colour calibration and are **not included**.

Only for personal testing by owners of compatible cameras. Keep the [Leica stock 1.216](https://leica-camera.com/sites/default/files/m9-1_216.upd) and its [official update instructions](https://leica-camera.com/en-int/downloads) available. M-E here means the CCD **Typ 220** (not Typ 240). Do not install on a different model. The firmware is unofficial. If the camera stops booting, the normal SD update recovery may be unavailable. The upstream emulator suite and the hardware update/rollback have not been run for this candidate. A passing container, checksum, font and translation check does not prove flash safety.

## Reproduce

Use the exact upstream commit and release asset, stock Leica 1.216, and the M Private Darkroom 1.6.0 source archive. All three binary inputs are digest checked by the builder. The job archives the output and JSON check report without adding Leica's firmware binary to the git tree.

```sh
python -m pip install pillow fonttools
python m9/firmware/build_candidate.py --upstream path/to/leica-m9 --base M9-2_014.UPD --stock m9-1_216.upd --darkroom M-Private-Darkroom-1.6.0-source.zip --out candidate
```

## Credits

Thanks to [LiJianle and the Leica M9 Pro Max contributors](https://github.com/LiJianle/leica-m9) for the upstream firmware research, tools and documented validation. The upstream [MIT license](../Upstream-MIT.txt) remains included. Thanks to Sora Sagano for F5.6 (SIL OFL 1.1). Leica's original firmware and trademarks remain the property of their respective owners. Independent experimental work by Marvin, unaffiliated with Leica Camera AG or the upstream developers.

## Candidate 0.1 build result

[Build report and temporary artifact](https://github.com/marvinsir/leica-m-darkroom/actions/runs/51992104989/artifacts/17928934119) (seven-day retention; candidate can be rebuilt with the exact inputs above).

- `M9-3_001.UPD`, 9,555,428 bytes, SHA-256 `fe88f57c8f6a2089579617d8fbb64dcd98a0d871aeb3735ba1eee4a724030fb7`.
- Both font tables have 67 F5.6 substitutions with original metrics preserved. 32 Japanese translations added; two Chinese entries improved. Other translations were omitted for width or missing-glyph concerns.
- PWAD/TRANS/UPD round-trip identical, CRC valid. Only GUI/FONT1, GUI/FONT2 and GUI/TRANS differ from upstream. The buffer before the grain/date area has 13,568 bytes remaining.
- Physical camera and full upstream suite unverified.

## Next development stage

[Colour port research and calibration plan](COLOUR-RESEARCH.md) — all eight owned Darkroom LUTs now have an offline matrix/curve/residual approximation and numeric holdout measurements. Nothing from that simulation is inserted into the candidate. The Blackfin simulator build is being adapted to Linux with a target-specific objcopy; the complete upgrade and rollback verification remains pending.

## Candidate 0.2 — first in-camera colour engineering build

[CCD Classic hardware research candidate](CCD-CANDIDATE.md) · [M9 memory budget](MEMORY-BUDGET.md).
Reuses the existing 5207 slot without growing the UPD, the processing archive,
or the GUI buffer. The existing PROCESS archive has only 412 bytes of headroom.
The output is experimental and is not physically validated.

## Candidate 0.1 targeted simulator verification completed

[Blackfin simulator run](https://github.com/marvinsir/leica-m-darkroom/actions/runs/51992783157)
passed for the exact 0.1 SHA-256. The upstream Simplified Chinese UI test
produced 17 pictures and reported OK; the software SD updater successfully
installed candidate 0.1 over upstream v1.4 and reverted 0.1 to stock 1.216.
Both runs reported all updated partitions match and started with MENU.
This is a targeted simulator result, not the full upstream suite or a
physical M9/M-E test. Candidate 0.2 requires its own tests.

## Candidate 0.2 targeted simulator verification completed

[Encoder and dual-output run](https://github.com/marvinsir/leica-m-darkroom/actions/runs/51994803875):
30 stock sensor-correction tables matched (largest error 0); Disabled and 800T
JPEGs were byte-identical to 0.1; CCD JPEGs in both tested colour-space modes
were byte-identical to the numerical model. This confirms dispatch and packed
table arithmetic, not physical colour accuracy.
[Chinese UI, SD upgrade, and stock rollback](https://github.com/marvinsir/leica-m-darkroom/actions/runs/51994747799):
17 UI screenshots, update 0.1→0.2 and 0.2→1.216; all updated partitions matched
and MENU opened. Full upstream test suite and physical M9/M-E remain unverified.

## External SD colour-file research

[Stage 1 format and loader design](sd/README.md) — M9L1 is a bounded 6,152-byte
file carrying a single fixed-neutral post-tone residual. Host converter, eight
sample files, C validation and negative tests are implemented. No camera loader
is shipped and no UPD has changed. Seven looks pass the synthetic fit gate;
Silver Gelatin is research-only.
