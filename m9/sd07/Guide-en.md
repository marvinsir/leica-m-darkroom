# M Private Darkroom 0.7 • SD-only test

Unofficial. Hardware untested. Research targets are Leica M9 and CCD M-E (Typ 220). Excludes M9-P, M Monochrom and M-E Typ 240. An update failure can prevent startup and SD recovery. Keep this off working cameras.

1. Back up files, settings, profiles and numbering. An update may reset them. Check SHA256SUMS.txt, your exact model and starting firmware. The simulated upgrade starts from 0.6. Obtain stock 1.216 and the original instructions in advance.
2. If testing at your own risk, use a full battery and a backed-up spare card formatted by the camera. Copy only FIRMWARE/M9-3_007.UPD to the card root without renaming it. Safely eject, insert with power off, close the baseplate and turn on. Wait at least three seconds. Stop if there is a battery warning or no expected prompt. Once confirmed, leave power and card in place until instructed to restart.
3. Check About for Unofficial 0.7. Wait for writes to finish and switch off. On a separate shooting card free of updates, copy **M9BANK.M9B** from SHOOTING to the card root alongside DCIM. Keep the name unchanged.
4. Start with that card. Open **MENU → Film simulation → Film look**. Turn the wheel and press SET. Check your choice after upgrading. A retained legacy SD value maps to P160. Normal shutdown saves the choice. Return to the same row to switch while powered on, or choose **Off**.


**Quick change**　From shooting standby, hold DELETE. In the default layout, move left once from EV to Film look. Turn the wheel, then release DELETE. The panel remembers the last tool. Avoid this shortcut during playback, where DELETE is for deleting photos.

- **CCD**　CCD Classic
- **FRST**　Forest Chrome
- **AMBR**　Amber Negative
- **TYO**　Tokyo Night
- **P160**　Portrait 160
- **C250**　Cinema 250
- **T500**　Tungsten 500

Try TYO. After writing finishes, power down normally, restart and shoot without reselecting. Switch to CCD and shoot again. Use colour, sRGB and DNG + JPEG with fixed exposure and white balance. Compare JPEGs, previews, raw samples and write times. Stop on freezes or damaged images.

The menu shows the preference. A missing, invalid or misordered bank, or allocation failure, disables all seven effects for new shots. Correct the card and restart. Never hot-swap. Only the bundled bank is supported. No 0.6 M9LOOK.M9L, .cube, embedded 5207 or 800T. T500 means Tungsten 500. Monochrome bypasses colour correction.

Leica general instructions for reference only
https://leica-camera.com/sites/default/files/Instruction%20Firmware%20Update%20M8_M9_MM_ME_en_0.pdf
