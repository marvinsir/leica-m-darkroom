[繁體中文](https://github.com/marvinsir/leica-m-darkroom/blob/main/m9/sd07/Guide-zh-Hant.md) · [English](https://github.com/marvinsir/leica-m-darkroom/blob/main/m9/sd07/Guide-en.md) · [日本語](https://github.com/marvinsir/leica-m-darkroom/blob/main/m9/sd07/Guide-ja.md)

**M9 / CCD M-E (Typ 220) · 非官方測試版，實機未驗證 · Unofficial, hardware untested · 非公式・実機未検証**

[M9 0.7 Test 1 ZIP](https://github.com/marvinsir/leica-m-darkroom/releases/download/m9-v0.7-test.1/M9-SD-Only-0.7-Test1.zip) · [Android 1.6.1 APK](https://github.com/marvinsir/leica-m-darkroom/releases/download/v1.6.1/M-Private-Darkroom-1.6.1-arm64.apk) · [SHA-256](https://github.com/marvinsir/leica-m-darkroom/releases/download/m9-v0.7-test.1/SHA256SUMS.txt)

[Android 1.6.1 · ARM64 · Android 10+](https://github.com/marvinsir/leica-m-darkroom/releases/tag/v1.6.1) · [0.5 · 5207 / 800T](https://github.com/marvinsir/leica-m-darkroom/releases/tag/m9-v0.5-test.1) · [12 simulator tests](https://github.com/marvinsir/leica-m-darkroom/actions/runs/52157879445)

## 繁體中文

白天用 CCD 拍街景，入夜按住 DELETE 轉到 TYO。正常關機後，明天開機就能接著拍。想先試色，直接安裝 Android 版即可。

- **相機**　下載 M9-SD-Only-0.7-Test1.zip。先讀指南。更新卡只放 M9-3_007.UPD，拍攝卡根目錄放 M9BANK.M9B。選 MENU → Film simulation → Film look，按 SET 確認。七款一次載入，含 Off 在內的選擇會保留。缺檔或壞檔時，畫面仍顯示偏好，拍攝時停用色表。
- **手機**　隨附原版 Android 1.6.1（組建 40）。想保留機身 JPEG 的顏色，從「原色」開始。想重新顯影，用支援的 DNG 試 40 款 LUT 或自己的 .cube。請保留舊版與舊專案。
- **測試範圍**　12 項模擬測試通過。未驗證實機刷入、連拍或復原。請勿使用工作機。Source code 壓縮檔不含韌體。

## English

Start with CCD for a daylight walk, then switch to TYO at dusk. A normal shutdown saves the look for the next start. If you just want to explore colour, the Android app works independently.

- **Camera**　Download M9-SD-Only-0.7-Test1.zip and read the guide first. Use M9-3_007.UPD on the update card and M9BANK.M9B at the root of a separate shooting card. Open MENU → Film simulation → Film look and confirm with SET. All seven looks load together. Off is remembered too. An invalid or missing bank disables the effect even if the menu still shows your choice.
- **Phone**　The attached APK is the original Android 1.6.1 build 40. Choose Original to keep the camera JPEG’s colour. Open a supported DNG to try 40 LUTs or your own .cube. Keep older versions for their projects.
- **Testing**　12 simulator checks passed. Physical updating, burst shooting and recovery remain unverified. Avoid working cameras. The automatic source archives omit the updater.

## 日本語

昼の街歩きは CCD、日が暮れたら TYO に。通常どおり電源を切れば、次もその色で撮り始められます。まず色を試したい方は Android 版だけでも楽しめます。

- **カメラ**　M9-SD-Only-0.7-Test1.zip をダウンロードし、先にガイドをお読みください。更新用カードには M9-3_007.UPD だけを、撮影用カードの最上位には M9BANK.M9B を置きます。MENU → Film simulation → Film look で選び、SET で決定します。7 種類をまとめて読み込み、Off も記憶します。ファイルがない場合や破損している場合は、表示が残っていても色は適用されません。
- **スマホ**　同梱の APK は公開済みの Android 1.6.1（ビルド 40）です。JPEG の色を生かすなら「元の色」から。対応する DNG なら、40 種類の LUT やお手持ちの .cube も試せます。編集履歴のある旧版は残してください。
- **検証範囲**　シミュレーターで 12 項目を確認しました。実機での更新、連写、復旧は未検証です。普段お使いのカメラでのテストはお控えください。自動生成の Source code に更新ファイルは含まれません。

![Film look](https://raw.githubusercontent.com/marvinsir/leica-m-darkroom/m9-v0.7-test.1/m9/sd07/MENU/MENU1.png) ![Tokyo Night](https://raw.githubusercontent.com/marvinsir/leica-m-darkroom/m9-v0.7-test.1/m9/sd07/MENU/RECALL.png)

[致謝 · Credits · 謝辞](https://github.com/marvinsir/leica-m-darkroom/blob/main/m9/sd07/CREDITS.md)　[LiJianle](https://github.com/LiJianle/leica-m9) · [ZexinLiu725](https://github.com/ZexinLiu725/leica-m9-film) · [F5.6](https://www.dotcolon.net/) · Marvin
