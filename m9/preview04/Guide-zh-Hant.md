# M Private Darkroom 0.4 Preview 1 ｜ 第一次用，先試一張照片

用電腦試色不需要相機，也不用安裝 App。若你想在手機顯影 DNG 或輸出照片，請從 Android 版開始。

[下載預覽版](https://github.com/marvinsir/leica-m-darkroom/releases/tag/m9-v0.4-preview.1) · [40 款色彩指南](Color-zh-Hant.md) · [來源與致謝](CREDITS.md)

## 用同一張照片比較

1. 在電腦解壓縮 M9-SD-Color-0.4-p1.zip，雙擊 START.html。只想試色也可單獨下載 HTML。照片在本機處理，不會上傳。
2. 用「開啟照片」選一張 sRGB JPEG、PNG 或 WebP，檔案上限 40 MiB。建議先用同時有膚色、紅色物件和白牆的照片。拖動分界線，左邊是原圖，右邊是套色結果。預覽長邊上限為 1,600 像素。
3. 白天先看 CCD Classic 的紅色，再看 Portrait 160 的膚色。拍酒吧時，對比 Tokyo Night 的冷色暗部和 Tungsten 500 的琥珀燈光。風景可試 Forest Chrome，黃昏可試 Amber Negative，想壓低彩度可試 Cinema 250。
4. 若要使用 SD 卡，將 LOOKS 資料夾複製到卡上，用電腦讀卡機連接，點「讀取 .M9L」並選取一個檔案。程式會逐位元組核對七款原檔。檔案不符時保留上次選擇。無須格式化卡片。

## 和 Android 版有什麼關係

[Android 1.6.1 正式版](https://github.com/marvinsir/leica-m-darkroom/releases/tag/v1.6.1) 適用 Android 10 以上 ARM64 裝置。點 M 圖示可核對組建 40。舊版的專案不會自動轉移，請先保留舊版。

在手機上開啟原始 DNG 或照片。顯影時選「原色」，再從 LUT 選同名方案，或匯入 ANDROID 資料夾內的 33³ .cube，調整強度後儲存副本。若先用「快速」套用 M9 風格，再疊加 LUT，效果會與從原色開始不同。已套色的 JPEG 再加一次同名 LUT 也會改變效果。

Android 版有 40 款原創 LUT。這次挑出 7 款，將每款轉成 6,152 bytes 的 M9L 檔案，供電腦預覽及建置工具使用。兩邊採用相同設計，取樣和色彩處理不同，不能保證逐像素相同。Silver Gelatin 暫時只建議在 App 使用。Tungsten 500 和機內原有的 800T 是不同方案。

## 機身研究版

僅以 M9 和 CCD 版 M-E (Typ 220) 為目標。M9-P、M Monochrom、M-E (Typ 240) 不適用。**機身不能直接讀取 .M9L、.M9F 或 .cube。** 公開下載包不含 UPD。原廠用戶只需前兩節即可試色。

已有 0.3 測試檔的開發者，可在解壓目錄用 Python 3.10 以上執行下列指令。請將路徑換成本機檔案，輸出至電腦上的新資料夾。

```sh
python build04.py --base M9-3_003.UPD --look LOOKS/TOKYO.M9L --out output-tokyo
python build04.py --base M9-3_003.UPD --legacy M9-3_001.UPD --out output-5207
```

第一行建立 Tokyo Night 版本。第二行需另備 0.1，還原原先 5207。兩者是獨立選項。每個版本都保留關閉、800T 和一個指定色彩位置。5207 與 CCD 無法同時啟用。變更色彩需重新建置，請勿為試色反覆刷機。

工具會核對輸入及輸出雜湊值，拒絕覆寫。每個輸出固定 9,555,428 bytes，PROCESS 餘 412 bytes。僅 CCD 版本完成模擬介面、升級與回刷測試。所有版本均未真機驗證，更新失敗可能無法開機或經 SD 卡復原。請勿在工作機上安裝。Adobe RGB 和實拍色準仍待檢驗。
