# M Private Darkroom 0.3 ｜ M9、M-E (Typ 220)

**非官方技術測試版，尚未在兩款實機上驗證。** 僅以 M9 和 CCD 版 M-E (Typ 220) 為目標。M9-P、M Monochrom、M-E (Typ 240) 等其他機身不在本次範圍。模擬通過也不能保證真機更新或復原。無法開機時，SD 卡更新可能無法使用。

![從 BF547 模擬器擷取的 320 × 240 About 畫面](Marvin-About.png)

## 版本和版權

0.3 沿用 [0.2 的 CCD Classic](CCD-CANDIDATE.md)。在固件資訊頁使用 [M Private Darkroom v1.6.0](https://github.com/marvinsir/leica-m-darkroom/releases/tag/v1.6.0) 的原始向量圖標 `app/res/drawable/darkroom_icon.xml` 和應用內署名 **© 2026 Marvin (marvinsir)**。圖標分為兩個 44 像素的圖層，使用既有字庫的未用空間。署名適用於 Marvin 的設計和專案改動。原廠固件、商標、第三方字體和工具的權利歸各自權利人所有。

- 與 0.2 比較，僅改 GUI/FONT1 的兩枚字形和 BF547 的 About 字串、排版資料。保留原有按鍵、介面語言、色表及處理指令。
- 內置選項仍為關閉、CCD、800T。CCD 在 0.2 已取代 5207。**0.3 沒有外置色表選單，無法直接讀取 .cube、.M9F 或 .M9L。**
- 檔案長度 9,555,428 bytes。PROCESS 佔用 4,193,892 / 4,194,304 bytes，餘 412 bytes。字庫及翻譯資料距下一個緩衝區尚餘 13,568 bytes。這兩項餘量不能合併當作可用空間。
- SHA-256 `153b7a12f93432c33811f27e11b93046b1aa1d905bed64116ddeb377ceac068b`。

[模擬測試記錄](https://github.com/marvinsir/leica-m-darkroom/actions/runs/52009604335) ｜ BF547 模擬通過 About 顯示、S / C 切換、退出及簡中介面 17 張畫面檢查。模擬 SD 更新 0.2 → 0.3、0.3 → 原廠 1.216 均通過分區比對，重新啟動後可顯示 MENU。

## SD 卡色表研究

以下各項獨立執行，未合併進更新檔。替換模擬器記憶體的測試會暫時佔用 About 頁，測試結束即丟棄。

| 測試 | 已驗證範圍 | 待驗證 |
| --- | --- | --- |
| [主機讀取與選擇](https://github.com/marvinsir/leica-m-darkroom/actions/runs/52010157345) | 6,739 組 C 與 Python 驗證。8 款的選擇、拔卡、讀取失敗及連拍期間 JPEG 和縮圖共用同一色表的模型 | 真機的檔案生命週期、佇列和記憶體 |
| [FAT32 讀取](https://github.com/marvinsir/leica-m-darkroom/actions/runs/52009848777) | BF547 以 6,153 bytes 為上限讀取根目錄的 M9LOOK.M9L，主機檢查內容。正常、缺檔、短檔、超長和破損共五種 | 不同卡、移除及重插 |
| [BF547 原生校驗](https://github.com/marvinsir/leica-m-darkroom/actions/runs/52010591704) | 9 / 9 通過。限定 Tokyo Night 的 64 bytes 檔頭，檢查長度、1,521 個節點與 CRC。正常檔回傳 6,084 bytes 色表的起始位置，8 種異常回傳空值。四種異常具有重新計算的有效 CRC | 通用檔名與標題、選單、多款切換、還原內置色表 |
| [模擬 JPEG 編碼](https://github.com/marvinsir/leica-m-darkroom/actions/runs/52010157411) | 逐款將 8 份色表放入虛擬記憶體。合成 YCbCr 輸出的 JPEG 位元組均與模型吻合，關閉和 800T 對照不變。縮圖為主機模型比對，共 802,048 組 | 同次開機的讀卡至成像、真實 DNG + JPEG、色準及速度 |

[色表格式和工具](sd/README.md) ｜ [八款擬合結果](sd/bank/manifest.json)

8 款能編碼並不代表擬合品質相同。7 款通過現有合成色樣門檻。Silver Gelatin 的單通道誤差第 95 百分位為 33 級，需要獨立黑白處理。Adobe RGB 尚未校準。

## 為何不能直接移植外部載入器

[參考專案](https://github.com/ZexinLiu725/leica-m9-film/tree/2cc72de6cffc03d4439bed6b68ca38f4c7d09220) 的 8 款 FS01 檔案均通過格式校驗，其中 5219 Classic 和 5219 Natural 的末段第一個位元組為 1，超出該版公開解碼器可接受的範圍。[樣本檢查結果](sd/fs01-results.json) 僅反映指定版本，不代表作者發行的固件讀取失敗。

比對 [runtime_vm.py](https://github.com/ZexinLiu725/leica-m9-film/blob/2cc72de6cffc03d4439bed6b68ca38f4c7d09220/src/film-sd/runtime_vm.py) 和 [step 141 改動清單](https://github.com/LiJianle/leica-m9/blob/647619d617c79f3dab7c5895c4c6dabad3b47cac/mods/m9-plus/mod-menu141.json)，五段候選區域合計 2,648 bytes，當中 2,641 bytes 與現有改動重疊，另有確認處理區的 112 bytes 全部重疊。兩者假設的 PROCESS 大小也差 156 bytes。[逐區結果](sd/layout-results.json) 計算改動清單涵蓋的位元組，不表示每一個位元組都與原廠值不同。

## 重現

在倉庫根目錄按 [建置和模擬流程](../../.github/workflows/m9-about.yml) 準備 0.2、上游工具和原始應用壓縮包。以下指令產生 0.3，並以本機兩份指定版本的來源對照重疊範圍。路徑 upstream 和 film 分別指向上文連結的兩個版本。

```sh
python m9/firmware/build_about.py --tools upstream/tools --base ccd/M9-3_002.UPD --darkroom source.zip --out about
python m9/firmware/sd/check_layout.py film/src/film-sd/runtime_vm.py upstream/mods/m9-plus/mod-menu141.json
python m9/firmware/sd/audit_m9f.py film/FILM --verify
python m9/firmware/sd/test_m9l.py
python m9/firmware/sd/test_loader.py
```

## 公開致謝

感謝 [LiJianle 及 Leica M9 Pro Max 貢獻者](https://github.com/LiJianle/leica-m9) 的固件基底、模擬器、色彩處理和 SD 讀取研究（[MIT](../Upstream-MIT.txt)），感謝 [ZexinLiu725](https://github.com/ZexinLiu725/leica-m9-film) 公開 FS01 規格、樣本和載入器研究（[MIT](sd/ZexinLiu725-MIT.txt)），以及 Sora Sagano 的 F5.6 字體（[SIL OFL 1.1](F5.6-OFL.txt)）。本專案獨立開發，未獲 Leica Camera AG 或上述作者背書。
