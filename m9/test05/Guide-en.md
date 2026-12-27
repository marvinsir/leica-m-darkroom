# M9 0.5 | Before you test

Unofficial, untested on physical cameras. Only Leica M9 and CCD M-E (Typ 220) are targets. Excludes M9-P, M Monochrom and M-E (Typ 240). A failed update could prevent startup and SD recovery. Do not use a working camera.

The interface changes F5.6 Latin glyphs, selected Japanese and Chinese text and Marvin’s About page. Off, 5207 and 800T match LiJianle v1.4. The 0.4 CCD slot returns to 5207. No SD look loader.

1. Check the exact model. Only stock 1.216 was simulated as the starting version. Obtain the original firmware and instructions in advance. Back up photographs, settings, numbering and profiles. An update can reset them.
2. Check M9-3_005.UPD against SHA256SUMS.txt and the expected 9,555,428 bytes. Stop on a mismatch. If you accept the risk, use a full battery and a backed-up spare card formatted in the camera. Copy only this UPD to the root without renaming it. Safely eject, insert with power off and close the bottom cover.
3. Switch on and wait at least three seconds. Stop if there is a battery warning or no expected prompt. Never force the update. After confirmation leave the card and power in place until prompted to restart.
4. Compare About with About.png, including Unofficial 0.5, the logo and red line. Check S/C, MENU return, Japanese WB and Chinese JPEG labels. At fixed exposure and white balance, shoot DNG + JPEG with Off, 5207 and 800T. Check thumbnails, desktop decoding and restart. Stop on freezes, write errors or corrupt images.
5. Report model, previous version, SD card, language, steps and results. Remove serial numbers, locations and personal images.

Leica’s general instructions do not certify this build.
https://leica-camera.com/sites/default/files/Instruction%20Firmware%20Update%20M8_M9_MM_ME_en_0.pdf
