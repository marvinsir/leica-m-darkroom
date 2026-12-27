## M9 0.6 · SD Only · Test 1

**非官方預發布版，尚未真機驗證。Unofficial prerelease, hardware untested. 非公式テスト版・実機未検証。**

[Download test kit · 下載測試包 · テスト版をダウンロード](https://github.com/marvinsir/leica-m-darkroom/releases/download/m9-v0.6-test.1/M9-SD-Only-0.6-Test1.zip) · [SHA-256](https://github.com/marvinsir/leica-m-darkroom/releases/download/m9-v0.6-test.1/SHA256SUMS.txt)

[繁體中文](https://github.com/marvinsir/leica-m-darkroom/blob/m9-v0.6-test.1/m9/sd06/Guide-zh-Hant.md) · [English](https://github.com/marvinsir/leica-m-darkroom/blob/m9-v0.6-test.1/m9/sd06/Guide-en.md) · [日本語](https://github.com/marvinsir/leica-m-darkroom/blob/m9-v0.6-test.1/m9/sd06/Guide-ja.md)

**Leica M9 · CCD M-E (Typ 220)**  
**Excluded** · M9-P / M Monochrom / M-E (Typ 240)

### 繁體中文

兩款機身均未實測。更新失敗可能導致無法開機或回刷，請勿使用工作機。只想試色可以先在電腦開啟包內的 `START.html`，無須更新相機。

- 請下載 `M9-SD-Only-0.6-Test1.zip`。GitHub 自動產生的 Source code 壓縮檔不含固件。解壓、核對檔案並閱讀指南，只將 `FIRMWARE` 資料夾內的 `M9-3_006.UPD` 放在更新卡根目錄，保留原檔名。
- 保留 0.5 字體、翻譯及 Marvin 的 About 頁。0.6 不內建 5207 或 800T，CCD Classic 也從 SD 卡讀取。
- 從 LOOKS 選一款，將 `M9LOOK.M9L` 放在另一張拍攝卡根目錄，開機後選 **Film simulation → Film look → SD**。每次開機一款，更換前等寫卡完成並正常關機。缺檔或壞檔時不套用色表，即使選單顯示 SD。無法直接匯入 .cube。

### English

Neither body has been tested. An update failure could prevent startup or recovery. Keep this off working cameras. To preview colours without flashing, open `START.html` on a computer.

Download the named test ZIP under Assets. GitHub's source archives omit the firmware. Verify the files and read the guide first. Keep the update file in FIRMWARE separate from the shooting card. The build retains the 0.5 typography, translations and Marvin's About screen. No built-in 5207 or 800T.

Put one `M9LOOK.M9L` at the shooting card root and select **Film simulation → Film look → SD**. One look per boot. Wait for writes to finish and power off before changing files. Missing or invalid files leave the effect off even when SD is selected. No direct .cube support.

### 日本語

どちらの機種も実機未検証です。更新に失敗すると起動や復旧ができなくなるおそれがあります。普段お使いのカメラでのテストはお控えください。色を試すだけなら、パソコンで `START.html` を開いてください。

Assets のテスト版 ZIP を選び、ファイルの照合と手順の確認を先に行ってください。Source code にはファームウェア本体は含まれません。0.5 の書体、翻訳、Marvin のロゴを継承し、5207 と 800T は非搭載です。

更新用とは別の撮影用カードの最上位に `M9LOOK.M9L` を一つだけ置き、起動後に **Film simulation → Film look → SD** を選びます。色を替えるときは書き込みの終了を待って電源を切ります。ファイルが欠落、破損している場合は SD 表示でも効果はかかりません。.cube の直接読み込みには対応していません。

### Seven looks · 七款外置色表 · 7 種類の色設定

CCD Classic · Forest Chrome · Amber Negative · Tokyo Night · Portrait 160 · Cinema 250 · Tungsten 500

![Simulator menu, not hardware](https://raw.githubusercontent.com/marvinsir/leica-m-darkroom/m9-v0.6-test.1/m9/sd06/MENU/2-MENU.png)

### Verification · 模擬驗證 · シミュレーター検証

Only 0.5 → 0.6 and 0.6 → stock 1.216 were tested in the simulated updater. A direct update from stock to 0.6 was not tested. 模擬升級起點僅為 0.5，未測原廠直升 0.6。純正から 0.6 への直接更新は未検証です。

`FIRMWARE/M9-3_006.UPD` · 9,555,428 bytes · SHA-256  
`6811ff4927cdfe4c88660173bdfab7794da29fe0bcb28e632fd881be13b4f1a5`

[Results](https://github.com/marvinsir/leica-m-darkroom/blob/m9-v0.6-test.1/m9/sd06/verification.json) · [0.5 built-in 5207 / 800T](https://github.com/marvinsir/leica-m-darkroom/releases/tag/m9-v0.5-test.1) · [Android 1.6.1](https://github.com/marvinsir/leica-m-darkroom/releases/tag/v1.6.1)

Thanks to [LiJianle and contributors](https://github.com/LiJianle/leica-m9), [ZexinLiu725](https://github.com/ZexinLiu725/leica-m9-film) and Sora Sagano. [Credits and licences](https://github.com/marvinsir/leica-m-darkroom/blob/m9-v0.6-test.1/m9/sd06/CREDITS.md). Independent project by Marvin, unaffiliated with Leica Camera AG.
