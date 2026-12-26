# Camera colour port — engineering stage 1

The original 33³ M Private Darkroom LUTs can be approximated offline using two continuous piecewise Q13 matrices, a monotonic 2048-entry neutral tone curve and a signed 17³ RGB residual. This is a capacity study in display-referred sRGB, not a bit-exact implementation of Leica's raw stage. None of this data is flashable and none is included in hardware-test candidate 0.1.

Run with the pinned 1.6.0 source:
```sh
python -m pip install numpy fonttools
python m9/firmware/fit_looks.py M-Private-Darkroom-1.6.0-source.zip --report research.json
```

`colour-fit-research.json` records numerical results with the matrix/curve arrays omitted to avoid mistaking them for camera-ready calibration. Each look is evaluated on 106,753 points: 65,536 uniform random RGB triples, 8,192 shadow-weighted triples, 257 neutral points and a 32³ grid. Source targets are interpolated from the original unquantized 33³ LUT. Numbers are absolute channel differences in 8-bit sRGB code values, not ΔE. Q13 matrices are checked for range, row sums and continuity at G=R. Signed residuals have no clipped entries.

| Darkroom look | MAE matrix/curve | MAE after residual | P95 after residual | Maximum after residual |
| --- | ---: | ---: | ---: | ---: |
| CCD Classic | 5.838 | 0.385 | 1.125 | 6.692 |
| Forest Chrome | 6.753 | 0.371 | 1.037 | 4.553 |
| Amber Negative | 6.695 | 0.375 | 0.964 | 11.997 |
| Tokyo Night | 6.693 | 0.392 | 1.147 | 7.245 |
| Silver Gelatin | 6.666 | 0.294 | 0.705 | 2.240 |
| Portrait 160 | 6.027 | 0.337 | 0.817 | 11.091 |
| Cinema 250 | 5.844 | 0.386 | 1.017 | 14.500 |
| Tungsten 500 | 6.061 | 0.404 | 1.191 | 10.953 |

The nominal per-look data in this research representation is 16,823 bytes (one pair of matrices, one u8 tone table, 17³×3 i8 residual). The camera consumes more or differently encoded data, including ISO families, colour-space variants, preview calibration and shared boundaries. Do not estimate spare flash or RAM using this number.

## Moving to the actual JPEG pipeline

- Use upstream [filmlook.py](https://github.com/LiJianle/leica-m9/blob/647619d617c79f3dab7c5895c4c6dabad3b47cac/tools/filmlook.py) and [look81.py](https://github.com/LiJianle/leica-m9/blob/647619d617c79f3dab7c5895c4c6dabad3b47cac/tools/look81.py) as references. Thanks to LiJianle and contributors for the research.
- Reconstruct the exact stage-141 matrices, tone remaps, residual index/format, shared boundaries and preview path. Fit against the rendered neutral DNG/JPEG pairs, not directly against decoded sRGB as done in this preliminary study.
- First hardware colour experiment should replace only one existing JPEG look slot with an owned original Darkroom look; retain disabled/original mode, preserve DNG, CCD calibration and all other slots. Verify sRGB, Adobe RGB, PULL 80, preview, JPEG and rollback. Expand later only after testing.
- Collect paired DNG+JPEG of each body (M9 and M-E Typ 220) under fixed daylight and tungsten WB, with a neutral gray scale or ColorChecker and a high-contrast scene. Include ISO 160 and PULL 80, no film simulation, standard contrast and saturation, sRGB. Keep original files and EXIF. A low-light scene and portrait help evaluate real-world colour and skin. Capture the same scenes in the selected upstream look for comparison. No camera serial number needs to be published.
- Use held-out shots and verify pixel differences, highlights, shadow detail, monochrome, half-frame uniformity, thumbnail alignment and repeated shots. Run upstream tests before hardware flashing, then test on each exact camera model.

Do not put the sRGB approximation into the release binary. Camera calibration and the upstream stage-specific implementation are still pending.
