# M Private Darkroom 0.6 • SD-only test

Unofficial. Hardware untested. Research targets are Leica M9 and CCD M-E (Typ 220). Excludes M9-P, M Monochrom and M-E Typ 240. An update failure can prevent startup and SD recovery. Keep this off working cameras. For desktop previews, open START.html without updating a camera.

1. Back up files, settings, profiles and numbering. An update may reset them. Check SHA256SUMS.txt, your exact model and starting firmware. The simulated upgrade starts from 0.5. Obtain stock 1.216 and the original instructions in advance.
2. If testing at your own risk, use a full battery and a backed-up spare card formatted by the camera. Copy only FIRMWARE/M9-3_006.UPD to the card root without renaming it. Safely eject, insert with power off, close the baseplate and turn on. Wait at least three seconds. Stop if there is a battery warning or no expected prompt. Once confirmed, leave power and card in place until instructed to restart.
3. Check About for Unofficial 0.6. Shut down after writing stops. On a separate shooting card with no update files, place ONE M9LOOK.M9L beside DCIM. Copy from a single LOOKS subfolder or export it from START.html. Remove any browser-added suffix. Load the saved file back into the viewer to check it.
4. Start with the card inserted. Select **Film simulation → Film look → SD** (or **Off** to disable), using colour, sRGB and DNG + JPEG. SD shows a preference, not confirmation of a successful read. Switch off after writes finish before swapping files. One accepted file per boot. No hot swapping, list browsing or arbitrary .cube support. No embedded 5207, 800T or CCD Classic. Missing or invalid files leave the effect off for new shots.
5. Keep exposure, framing and white balance fixed. Compare Off, CCD Classic and Tokyo Night on separate boots. Inspect the thumbnails, full JPEG, RAW data, restart behaviour and write times. Avoid forced ejection or power loss. Stop on freezes or corrupt files.

Leica general instructions, for reference only
https://leica-camera.com/sites/default/files/Instruction%20Firmware%20Update%20M8_M9_MM_ME_en_0.pdf
