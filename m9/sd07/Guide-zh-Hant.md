# M9 與手機暗房使用指南

[繁體中文](https://github.com/marvinsir/leica-m-darkroom/blob/main/m9/sd07/Guide-zh-Hant.md) · [English](https://github.com/marvinsir/leica-m-darkroom/blob/main/m9/sd07/Guide-en.md) · [日本語](https://github.com/marvinsir/leica-m-darkroom/blob/main/m9/sd07/Guide-ja.md)

[M9 0.7 Test 1 ZIP](https://github.com/marvinsir/leica-m-darkroom/releases/download/m9-v0.7-test.1/M9-SD-Only-0.7-Test1.zip) · [Android 1.6.1 APK](https://github.com/marvinsir/leica-m-darkroom/releases/download/v1.6.1/M-Private-Darkroom-1.6.1-arm64.apk) · [SHA-256](https://github.com/marvinsir/leica-m-darkroom/releases/download/m9-v0.7-test.1/SHA256SUMS.txt)

**想先看顏色，可以直接從手機開始。** Android 版能處理手機照片和支援的 RAW，不必更新相機。想讓 M9 每次開機沿用上一次的色彩，再考慮 0.7 測試版。喜歡 5207 或 800T 的用戶，可以保留 0.5 內置版。

## 我的起手設定

選彩色、sRGB、DNG + JPEG Fine，先關閉顆粒和日期印記。白天帶著 CCD 出門，天黑後換 TYO。第一次比較時固定曝光、白平衡和構圖，先拍一張 Off 當對照。日常隨拍可改回自動白平衡。

## 七款色彩怎麼選

| 機身 | 色彩 | 建議場景 |
| --- | --- | --- |
| **Off** | — | 保留原有色彩，先拍一張作比較 |
| **CCD** | CCD Classic | 日光街拍，看看紅招牌和陰影 |
| **FRST** | Forest Chrome | 林間逆光，觀察明暗兩種綠 |
| **AMBR** | Amber Negative | 黃昏逆光人像，留意膚色與金色輪廓 |
| **TYO** | Tokyo Night | 夜街、霓虹與混合光源的吧台 |
| **P160** | Portrait 160 | 窗邊人像，看看臉頰與高光的過渡 |
| **C250** | Cinema 250 | 白天的街景、電影感的青綠暗部 |
| **T500** | Tungsten 500 | 鎢絲燈、暖木色與琥珀色酒液 |

## 回到手機，怎麼接著修？

1. 在 Android 10 以上的 ARM64 裝置安裝 [M 私人暗房 1.6.1](https://github.com/marvinsir/leica-m-darkroom/releases/download/v1.6.1/M-Private-Darkroom-1.6.1-arm64.apk)，點 M 確認組建 40。請保留舊版，舊專案與收藏不會自動搬過來。
2. 用讀卡機把照片複製到手機，點「匯入」。喜歡機身 JPEG 的顏色，就從「顯影 → 原色」開始，調整曝光或裁切。想重新配色，可另開支援的 DNG，在「顯影 → 快速」試試 M9 風格。
3. 在 LUT 裡比較 40 款原創色表，或匯入自己的 3D `.cube`。長按照片比較原圖，最後點「儲存副本」。機身和手機各自顯影，色彩可能有差異。

機身只用隨附的 `M9BANK.M9B`。手機不必安裝這個檔案，兩邊透過照片接續工作。

## 相機安裝與切換

> **0.7 Test 1**　僅供 Leica M9 和 CCD 版 M-E（Typ 220）研究。**兩款機身均未真機驗證。** 不適用於 M9-P、M Monochrom、M-E（Typ 240）。非官方更新可能使相機無法啟動或透過 SD 卡復原。請勿使用工作機。

1. 先在電腦解壓。核對 SHA256SUMS.txt 和相機型號，備份照片、用戶配置及檔案編號。更新可能重設這些設定。事先準備原廠 1.216 及其更新說明。模擬升級起點為 0.6，不能推定其他版本也能升級。
2. 如果決定測試，使用滿電電池和已備份、由相機格式化的備用卡。只把 FIRMWARE 裡的 M9-3_007.UPD 放在卡片根目錄，檔名保持不變。安全退出，關機插卡並扣好底蓋。開機後先等至少 3 秒，出現預期的更新提示才繼續。電量不足或未出現預期提示就停止。更新期間切勿拔卡、斷電或打開底蓋，依提示重新啟動。
3. 在 About 頁確認 Unofficial 0.7。等寫卡完成再關機。另備一張不含更新檔的拍攝卡，將 SHOOTING 資料夾裡的 **M9BANK.M9B** 複製到根目錄，與 DCIM 同一層。保留原檔名，整份檔案只要複製一次。

## 第一次選色

開機後進入 **MENU → Film simulation → Film look**，轉動滾輪選擇，按 SET 確認。第一次使用先核對選項，舊的 SD 設定值若沿用會對應到 P160。之後正常關機會記住選擇。想換色時回到同一列，無須關機或更換檔案。選 **Off** 即可停用。

**快調**　拍攝待機時按住 DELETE。若使用預設配置且目前停在 EV，按一次左鍵移到 Film look，轉動滾輪換色後鬆開 DELETE。之後再按住 DELETE 可直接回到上次使用的功能。請在拍攝待機畫面操作，回放時 DELETE 是刪除鍵。

模擬器畫面

![Film look · CCD](https://raw.githubusercontent.com/marvinsir/leica-m-darkroom/m9-v0.7-test.1/m9/sd07/MENU/MENU1.png) ![DELETE · Tokyo Night](https://raw.githubusercontent.com/marvinsir/leica-m-darkroom/m9-v0.7-test.1/m9/sd07/MENU/RECALL.png)

## 開機記憶與檢查

例如，晚上選 TYO 拍街景，等寫卡完成再關機。下次開機直接拍一張，確認仍套用 Tokyo Night。再換成 CCD 拍同一場景，比對兩張 JPEG。

## 使用限制

選單顯示偏好，無法證明檔案已成功讀入。缺檔、檔案損壞、排列不符或分配記憶體失敗時，整組停用。修正檔案後重新開機，請勿熱插拔。這版只讀隨附的七款組合檔，無須複製 0.6 的 M9LOOK.M9L，不支援直接載入 .cube。機身沒有內建 5207 或 800T。T500 是 Tungsten 500。七款色表只處理彩色 JPEG 與縮圖。模擬測試中，DNG 的原始感光資料保持一致。黑白模式不套用。

## 第一輪記錄

使用彩色、sRGB、DNG + JPEG。固定鏡頭、曝光和白平衡，先測關閉，再用 CCD Classic 和 Tokyo Night 各拍一組。檢查回放、縮圖、完整 JPEG、DNG、重啟和寫卡時間。出現黑屏、異常發熱、寫卡故障或畫面破損時停止測試。請不要以實機拔卡或斷電來測試異常處理。

原廠更新操作參考（Leica 未認證本版）
https://leica-camera.com/sites/default/files/Instruction%20Firmware%20Update%20M8_M9_MM_ME_en_0.pdf

[Android](https://github.com/marvinsir/leica-m-darkroom/tree/main/docs/v1.6.1) · [0.5 · 5207 / 800T](https://github.com/marvinsir/leica-m-darkroom/releases/tag/m9-v0.5-test.1) · [0.7 Test 1](https://github.com/marvinsir/leica-m-darkroom/releases/tag/m9-v0.7-test.1) · [12 tests](https://github.com/marvinsir/leica-m-darkroom/actions/runs/52157879445) · [Credits](https://github.com/marvinsir/leica-m-darkroom/blob/main/m9/sd07/CREDITS.md)
