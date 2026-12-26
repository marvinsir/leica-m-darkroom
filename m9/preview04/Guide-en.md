# M Private Darkroom 0.4 Preview 1 | Start with one photo

Use a computer to compare colors without a camera or app. For DNG development and full-size exports, start with the Android app.

[Preview downloads](https://github.com/marvinsir/leica-m-darkroom/releases/tag/m9-v0.4-preview.1) · [All 40 looks](Color-en.md) · [Credits](CREDITS.md)

## Compare the same frame

1. Extract M9-SD-Color-0.4-p1.zip on a computer and open START.html. The standalone HTML download also works. Photos stay on your device.
2. Select Open photo and choose an sRGB JPEG, PNG or WebP up to 40 MiB. A portrait with a red object against a white wall makes a useful first test. Drag the divider. The original stays on the left, the look on the right. The preview is limited to 1,600 pixels on its longest edge.
3. Compare the reds in CCD Classic with skin tones in Portrait 160. For a bar interior, try the blue shadows of Tokyo Night against the amber lights of Tungsten 500. Try Forest Chrome for greenery, Amber Negative at dusk and Cinema 250 for muted color.
4. To work from an SD card, copy LOOKS to the card, connect it to your computer and choose Load .M9L. Select one file. The viewer compares every byte with the seven supplied originals. A rejected file leaves the last selection in place. No formatting is needed.

## How the Android app fits in

[Android 1.6.1](https://github.com/marvinsir/leica-m-darkroom/releases/tag/v1.6.1) runs on ARM64 devices with Android 10 or later. Tap M to confirm build 40. Keep the old app if you need earlier projects, which stay in that app.

Open your DNG or photo. In Develop, choose Original, then select the matching LUT or import its 33³ .cube from ANDROID. Adjust strength and save a copy. FAST adds an M9-inspired rendering first, which changes the result. Applying a look again to a styled JPEG doubles up the effect.

Seven of the 40 original looks have compact 6,152-byte M9L counterparts for the desktop viewer and builder. They share a design with the Android LUTs. Sampling and processing differ, so expect some variation. Use Silver Gelatin in the app for now. Tungsten 500 is distinct from the camera's 800T.

## Camera research build

Targets only the M9 and CCD M-E (Typ 220). Excludes M9-P, M Monochrom and M-E (Typ 240). **The camera cannot load .M9L, .M9F or .cube directly.** The public kit contains no UPD. Stock-camera owners can stop here.

Developers with an exact 0.3 test file can run either command in the extracted folder using Python 3.10 or later. Substitute your local paths and use a new output folder on the computer.

```sh
python build04.py --base M9-3_003.UPD --look LOOKS/TOKYO.M9L --out output-tokyo
python build04.py --base M9-3_003.UPD --legacy M9-3_001.UPD --out output-5207
```

The first builds Tokyo Night. The second also needs 0.1 and restores the previous 5207. Each variant has Off, 800T and one chosen look. CCD and 5207 share a slot. Changing the look requires a new build. Use the viewer to compare looks without repeated firmware updates.

The builder checks input and output digests and refuses to overwrite a file. Each build is 9,555,428 bytes with 412 bytes left in PROCESS. Only the CCD variant completed simulated UI, upgrade and rollback checks. None has been verified on physical hardware. A failed update can prevent startup and SD recovery. Keep this off production cameras. Adobe RGB and real-world color accuracy remain unverified.
