# M Private Darkroom 0.7 ｜ 純 SD 外置色表測試

僅供 Leica M9 和 CCD 版 M-E（Typ 220）研究。**兩款機身均未真機驗證。** 不適用於 M9-P、M Monochrom、M-E（Typ 240）。非官方更新可能使相機無法啟動或透過 SD 卡復原。請勿使用工作機。

## 開拍前

1. 先在電腦解壓。核對 SHA256SUMS.txt 和相機型號，備份照片、用戶配置及檔案編號。更新可能重設這些設定。事先準備原廠 1.216 及其更新說明。模擬升級起點為 0.6，不能推定其他版本也能升級。
2. 如果決定測試，使用滿電電池和已備份、由相機格式化的備用卡。只把 FIRMWARE 裡的 M9-3_007.UPD 放在卡片根目錄，檔名保持不變。安全退出，關機插卡並扣好底蓋。開機後先等至少 3 秒，出現預期的更新提示才繼續。電量不足或未出現預期提示就停止。更新期間切勿拔卡、斷電或打開底蓋，依提示重新啟動。
3. 在 About 頁確認 Unofficial 0.7。等寫卡完成再關機。另備一張不含更新檔的拍攝卡，將 SHOOTING 資料夾裡的 **M9BANK.M9B** 複製到根目錄，與 DCIM 同一層。保留原檔名，整份檔案只要複製一次。

## 第一次選色

開機後進入 **MENU → Film simulation → Film look**，轉動滾輪選擇，按 SET 確認。第一次使用先核對選項，舊的 SD 設定值若沿用會對應到 P160。之後正常關機會記住選擇。想換色時回到同一列，無須關機或更換檔案。選 **Off** 即可停用。


**快調**　拍攝待機時按住 DELETE。若使用預設配置且目前停在 EV，按一次左鍵移到 Film look，轉動滾輪換色後鬆開 DELETE。之後再按住 DELETE 可直接回到上次使用的功能。請在拍攝待機畫面操作，回放時 DELETE 是刪除鍵。

- **CCD**　CCD Classic
- **FRST**　Forest Chrome
- **AMBR**　Amber Negative
- **TYO**　Tokyo Night
- **P160**　Portrait 160
- **C250**　Cinema 250
- **T500**　Tungsten 500

例如，晚上選 TYO 拍街景，等寫卡完成再關機。下次開機直接拍一張，確認仍套用 Tokyo Night。再換成 CCD 拍同一場景，比對兩張 JPEG。

## 使用限制

選單顯示偏好，無法證明檔案已成功讀入。缺檔、檔案損壞、排列不符或分配記憶體失敗時，整組停用。修正檔案後重新開機，請勿熱插拔。這版只讀隨附的七款組合檔，無須複製 0.6 的 M9LOOK.M9L，不支援直接載入 .cube。機身沒有內建 5207 或 800T。T500 是 Tungsten 500。七款色表只處理彩色 JPEG 與縮圖。模擬測試中，DNG 的原始感光資料保持一致。黑白模式不套用。

## 第一輪記錄

使用彩色、sRGB、DNG + JPEG。固定鏡頭、曝光和白平衡，先測關閉，再用 CCD Classic 和 Tokyo Night 各拍一組。檢查回放、縮圖、完整 JPEG、DNG、重啟和寫卡時間。出現黑屏、異常發熱、寫卡故障或畫面破損時停止測試。請不要以實機拔卡或斷電來測試異常處理。

原廠更新操作參考（Leica 未認證本版）
https://leica-camera.com/sites/default/files/Instruction%20Firmware%20Update%20M8_M9_MM_ME_en_0.pdf
