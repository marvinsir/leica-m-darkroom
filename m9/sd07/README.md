# M Private Darkroom 0.7 · SD Only · Test 1

**Leica M9 / CCD M-E (Typ 220) · 非官方研究版，尚未實機驗證 · No physical camera tests · 非公式・実機未検証**

[M9 0.7 Test 1 ZIP](https://github.com/marvinsir/leica-m-darkroom/releases/download/m9-v0.7-test.1/M9-SD-Only-0.7-Test1.zip) · [Android 1.6.1 APK](https://github.com/marvinsir/leica-m-darkroom/releases/download/v1.6.1/M-Private-Darkroom-1.6.1-arm64.apk) · [SHA-256](https://github.com/marvinsir/leica-m-darkroom/releases/download/m9-v0.7-test.1/SHA256SUMS.txt)

[繁體中文](Guide-zh-Hant.md) · [English](Guide-en.md) · [日本語](Guide-ja.md) · [Credits](CREDITS.md)

[18 張宣傳圖 · Poster gallery · 全18枚](https://github.com/marvinsir/leica-m-darkroom/tree/main/m9/sd07/posters)　[ZIP · 繁中 / 日本語 / EN](https://github.com/marvinsir/leica-m-darkroom/releases/download/m9-v0.7-test.1/M9-07-Android-161-Posters.zip)

### 選一次，開機就能拍

把 M9BANK.M9B 放在拍攝卡根目錄。第一次選好色彩，按 SET 確認，等寫卡完成後正常關機。下一次開機就沿用上次設定。換色時從 Film simulation → Film look 切換，無須重開機。想停用就選 Off。拍攝卡請勿放更新檔。

### Pick once and keep shooting

Place M9BANK.M9B at the root of the shooting card. Select a look in Film simulation → Film look and press SET. After a normal shutdown your selection is recalled at startup. Switch looks without rebooting or choose Off to disable. Keep the update file off the shooting card.

### 一度選んだ色で、次の一枚も

撮影用カードの最上位に M9BANK.M9B を置きます。Film simulation → Film look で色を選び、SET で決定してください。通常どおり電源を切ると、次回は前回の色で撮影できます。色を変えるたびに電源を入れ直す必要はありません。解除は Off です。撮影用カードには更新ファイルを入れないでください。

### DELETE · 快調 · クイック操作

在拍攝待機畫面按住 DELETE，預設從 EV 按左鍵切到 Film look，轉動滾輪，放開即完成。請避開回放畫面。在預設 INFO 狀態頁也可以按住 DELETE 開啟快調。

Hold DELETE in shooting standby, press left from EV to Film look in the default layout, turn the wheel and release. Avoid playback mode.

撮影待機中に DELETE を押しながら、初期配置の EV から左キーで Film look へ移り、ダイヤルで色を選びます。再生中は操作しないでください。

![MENU](MENU/MENU1.png) ![DELETE](MENU/RECALL.png)

[12 simulator tests](https://github.com/marvinsir/leica-m-darkroom/actions/runs/52157879445) · [Android 1.6.1](https://github.com/marvinsir/leica-m-darkroom/tree/main/docs/v1.6.1)

### Technical notes

- This build uses the project’s 0.6 Test 1 image and its seven original colour tables. It retains the display typeface, localization and Marvin’s About page. No built-in 5207 or 800T.
- The shooting card holds one ordered bank of seven 6,152-byte M9L1 files. The loader requests 43,065 bytes once, including a byte to detect an oversized file. Each header, node range, CRC and slot must pass before enabling the bank. Use only the supplied file. These checks detect format errors and do not authenticate third-party data.
- The image pipeline records a pair of neutral tone and matrix indices per exposure. JPEG and thumbnail processing derive the look from that pair. Switching leaves the original payload intact for pending frames. Physical burst and memory-pressure tests are outstanding.
- The saved preference is independent of card validity. An absent or invalid bank disables correction for new frames. The menu still shows the preference. Restart normally after fixing or replacing the shooting card.
- See [simulation records](verification.json) and [source](https://github.com/marvinsir/leica-m-darkroom/tree/main/m9/sd07). Simulator results cannot establish hardware compatibility, safe rollback or reliable recovery.

### Reproduce the build

Use the pinned [LiJianle source](https://github.com/LiJianle/leica-m9/tree/647619d617c79f3dab7c5895c4c6dabad3b47cac) as the upstream directory. Extract FIRMWARE/M9-3_006.UPD from [0.6 Test 1](https://github.com/marvinsir/leica-m-darkroom/releases/tag/m9-v0.6-test.1) into the project root. Run from this repository with Python assertions enabled.

```sh
PYTHONPATH=upstream/tools:upstream/emu python3 m9/sd07/build07.py M9-3_006.UPD output07
```

The output directory contains M9-3_007.UPD and M9BANK.M9B. Compare their SHA-256 values with verification.json. The two files are for different cards. Read the guide before testing. GitHub’s automatic source archives do not contain the updater.

