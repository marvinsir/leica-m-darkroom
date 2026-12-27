# From the M9 to the Android darkroom

[繁體中文](https://github.com/marvinsir/leica-m-darkroom/blob/main/m9/sd07/Guide-zh-Hant.md) · [English](https://github.com/marvinsir/leica-m-darkroom/blob/main/m9/sd07/Guide-en.md) · [日本語](https://github.com/marvinsir/leica-m-darkroom/blob/main/m9/sd07/Guide-ja.md)

[M9 0.7 Test 1 ZIP](https://github.com/marvinsir/leica-m-darkroom/releases/download/m9-v0.7-test.1/M9-SD-Only-0.7-Test1.zip) · [Android 1.6.1 APK](https://github.com/marvinsir/leica-m-darkroom/releases/download/v1.6.1/M-Private-Darkroom-1.6.1-arm64.apk) · [SHA-256](https://github.com/marvinsir/leica-m-darkroom/releases/download/m9-v0.7-test.1/SHA256SUMS.txt)

**Try the colours on your phone first.** The Android app works with phone photos and supported RAW files without a camera update. Consider the 0.7 camera test if you want to pick a look once and keep it across restarts. If you prefer the built-in 5207 or 800T, keep 0.5.

## A starting point

Try colour, sRGB and DNG + JPEG Fine. Leave grain and date printing off. Start with CCD by day and switch to TYO after dark. For an honest comparison, lock exposure, white balance and framing, then take an Off frame as a reference. Auto white balance is handy once you start walking again.

## Which look to try

| Menu | Look | Try it with |
| --- | --- | --- |
| **Off** | — | Reference frame with no SD look |
| **CCD** | CCD Classic | Daylight streets, red signs and shaded walls |
| **FRST** | Forest Chrome | Backlit foliage and deep greens |
| **AMBR** | Amber Negative | Golden-hour portraits with rim light |
| **TYO** | Tokyo Night | Neon, street lamps and mixed lighting at a bar |
| **P160** | Portrait 160 | Window portraits and soft highlights on skin |
| **C250** | Cinema 250 | Daytime city scenes and cool shadows |
| **T500** | Tungsten 500 | Tungsten lamps, wood and amber whisky |

## Continue on Android

1. Install [M Private Darkroom 1.6.1](https://github.com/marvinsir/leica-m-darkroom/releases/download/v1.6.1/M-Private-Darkroom-1.6.1-arm64.apk) on Android 10 or newer, ARM64. Tap M to check for build 40. Keep the older app for its projects and favourites.
2. Copy photos to your phone with a card reader and tap **Import**. To keep a camera JPEG’s colour, start in **Develop → Original** and adjust exposure or crop. To start over, open a supported DNG separately and try **Develop → FAST** for an M9-inspired rendering.
3. Compare 40 original LUTs or import a 3D `.cube`. Press and hold the photo to compare it with the original, then choose **Save Copy**. The two rendering pipelines may produce different colours.

Transfer the photo between devices. The camera needs the supplied `M9BANK.M9B` on its shooting card. The Android app works independently.

## Camera installation and selection

> **0.7 Test 1**　Unofficial. Hardware untested. Research targets are Leica M9 and CCD M-E (Typ 220). Excludes M9-P, M Monochrom and M-E Typ 240. An update failure can prevent startup and SD recovery. Keep this off working cameras.

1. Back up files, settings, profiles and numbering. An update may reset them. Check SHA256SUMS.txt, your exact model and starting firmware. The simulated upgrade starts from 0.6. Obtain stock 1.216 and the original instructions in advance.
2. If testing at your own risk, use a full battery and a backed-up spare card formatted by the camera. Copy only FIRMWARE/M9-3_007.UPD to the card root without renaming it. Safely eject, insert with power off, close the baseplate and turn on. Wait at least three seconds. Stop if there is a battery warning or no expected prompt. Once confirmed, leave power and card in place until instructed to restart.
3. Check About for Unofficial 0.7. Wait for writes to finish and switch off. On a separate shooting card free of updates, copy **M9BANK.M9B** from SHOOTING to the card root alongside DCIM. Keep the name unchanged.
4. Start with that card. Open **MENU → Film simulation → Film look**. Turn the wheel and press SET. Check your choice after upgrading. A retained legacy SD value maps to P160. Normal shutdown saves the choice. Return to the same row to switch while powered on, or choose **Off**.

**Quick change**　From shooting standby, hold DELETE. In the default layout, move left once from EV to Film look. Turn the wheel, then release DELETE. The panel remembers the last tool. Avoid this shortcut during playback, where DELETE is for deleting photos.

Simulator screens

![Film look · CCD](https://raw.githubusercontent.com/marvinsir/leica-m-darkroom/m9-v0.7-test.1/m9/sd07/MENU/MENU1.png) ![DELETE · Tokyo Night](https://raw.githubusercontent.com/marvinsir/leica-m-darkroom/m9-v0.7-test.1/m9/sd07/MENU/RECALL.png)

## Check recall and fallback

Try TYO. After writing finishes, power down normally, restart and shoot without reselecting. Switch to CCD and shoot again. Use colour, sRGB and DNG + JPEG with fixed exposure and white balance. Compare JPEGs, previews, raw samples and write times. Stop on freezes or damaged images.

The menu shows the preference. A missing, invalid or misordered bank, or allocation failure, disables all seven effects for new shots. Correct the card and restart. Never hot-swap. Only the bundled bank is supported. No 0.6 M9LOOK.M9L, .cube, embedded 5207 or 800T. T500 means Tungsten 500. Monochrome bypasses colour correction.

Leica general instructions for reference only
https://leica-camera.com/sites/default/files/Instruction%20Firmware%20Update%20M8_M9_MM_ME_en_0.pdf

[Android](https://github.com/marvinsir/leica-m-darkroom/tree/main/docs/v1.6.1) · [0.5 · 5207 / 800T](https://github.com/marvinsir/leica-m-darkroom/releases/tag/m9-v0.5-test.1) · [0.7 Test 1](https://github.com/marvinsir/leica-m-darkroom/releases/tag/m9-v0.7-test.1) · [12 tests](https://github.com/marvinsir/leica-m-darkroom/actions/runs/52157879445) · [Credits](https://github.com/marvinsir/leica-m-darkroom/blob/main/m9/sd07/CREDITS.md)
