# M Private Darkroom 1.5.3 · 完整使用指南 · はじめてのガイド

[繁體中文](#繁體中文) · [English](#english) · [日本語](#日本語)

**[Download Android APK · 下載 Android 安裝檔 · Android版をダウンロード](https://github.com/marvinsir/leica-m-darkroom/releases/download/v1.5.3/M-Private-Darkroom-1.5.3-arm64.apk)** · Android 10+ · ARM64

[Version notes / 更新說明 / 更新内容](https://github.com/marvinsir/leica-m-darkroom/releases/tag/v1.5.3) · [Original LUT design / 40 款原創色表的設計理念 / LUTの設計](https://github.com/marvinsir/leica-m-darkroom/wiki/Original-Film-LUT-Design)

| 繁體中文 | English | 日本語 |
| --- | --- | --- |
| [<img src="Poster-zh-TW.jpg" width="240" alt="繁體中文功能海報">](Poster-zh-TW.jpg) | [<img src="Poster-en.jpg" width="240" alt="English feature poster">](Poster-en.jpg) | [<img src="Poster-ja.jpg" width="240" alt="日本語機能ポスター">](Poster-ja.jpg) |

## 繁體中文

**把相簿、相機 RAW 和翻拍底片，帶進同一間手機暗房。** M 私人暗房是 Marvin 為自己的攝影工作流程做的 Android App。從日常快照到一整卷底片，都能在手機上離線處理。Leica M9 的 CCD 色彩是開發靈感之一，40 款原創色表也從電影、反轉片、銀鹽印相和早期小型數位相機取材。

### 安裝與第一張照片

1. 從上方下載 ARM64 APK，使用手機的檔案管理員開啟。若 Android 詢問是否允許這個來源安裝 App，系統會提供設定入口。已安裝同簽章的 1.5.0 或 1.5.1，可以直接覆蓋安裝。
2. 點 **匯入**，先選一張熟悉的 JPEG，或開啟 PNG、支援的相機 RAW。點 **LUT → 內建色表**，試 **經典 CCD**，強度先設 50%。想試黑白，可選 **銀鹽黑白**。
3. 點 **原圖**來回比較，雙指放大看細節。試著到 **進階 → 暗房質感** 加一些顆粒，再按 **儲存副本**，選擇格式與大小。成品會存到相簿的 **M Private Darkroom**。

### 依照照片選工具

| 想做什麼 | 到哪裡操作 |
| --- | --- |
| **選色、換風格** | **LUT → 內建色表** 有 40 款原創色表，34 款彩色、6 款黑白，強度可調。可試經典 CCD、自然負片、鎢絲電影或銀鹽黑白。用 **載入 .cube** 也可加入適用於 sRGB 照片的 3D 色表。主畫面另有 M9 快速、高畫質、完整和黑白顯影。完整模式可選日光、陰天、暖光或拍攝原色，再微調色溫。 |
| **加顆粒、光暈和印相質感** | **進階 → 暗房質感** 有 13 項調整、12 款配方。可調顆粒大小、紅色光暈、亮部柔光、密度、數位質感和相紙響應，也能複製或貼上配方 JSON。彩色顆粒的強度隨底片顆粒變化。彩色的 **紙基暖度** 可獨立加暖。黑白的 **相紙色調** 可從 −100 冷藍調到 +100 暖調，0 為中性灰階。兩個滑桿在相紙響應為 0 時均有效。|
| **修正光源偏色** | **進階 → 白平衡** 提供拍攝時設定、光源預設、K 值和灰點滴管。RAW 在顯影時調整感光元件通道增益，JPEG 和 PNG 在線性 RGB 中校正。RAW 能否開啟取決於相機型號和壓縮方式。 |
| **修正構圖和明暗** | 在 **進階** 裁切、自由旋轉或畫線拉正；調整曝光、亮部、陰影、黑位、中間調、白位、局部反差、銳利度和暗角。上下拖動分隔線可改變預覽大小。景深與散景提供三種本機模型選擇，其中大型模型需另外安裝。 |
| **回到先前的編修** | 用回退逐步撤銷，或從 **歷史圖庫** 繼續編修。重新開啟歷史專案時，手機需仍能讀取原始照片。用 **設定** 切換繁中、簡中、英文、日文或顯示按鈕圖示。 |

### 翻拍底片與整批輸出

1. 用手機或相機均勻翻拍底片，留一小段未曝光的透明片邊。在 **進階 → 底片掃描** 選彩色或黑白負片，匯入翻拍檔。
2. 彩色負片可選八款片種設定。用放大檢視取樣未曝光片邊，避開齒孔和反光，讓 App 校正片基與橙罩，再調黑點、白點、色溫和色偏。
3. 同一卷、同樣的光源與翻拍條件下，可用 **鎖定本卷色彩** 共用校正，將顯影預設 **套用多張**，最後 **整批輸出**。若個別照片輸出失敗，可只重試失敗項目。
4. **儲存副本**支援 JPEG、PNG，以及原片解碼尺寸或自訂尺寸。可以保留比例、裁切、補黑邊或拉伸。大尺寸輸出受手機記憶體限制，遇到失敗可改用標準尺寸。

### 1.5.3 新增的清空歷史紀錄

開啟 **進階 → 設定 → 清空歷史紀錄**。確認後，App 會關閉目前的編修，並刪除歷史圖庫中的編修專案、編修設定和縮圖。原始照片、已輸出的成品、匯入的 LUT 和 App 設定會保留。清除的編修紀錄無法復原，請先儲存想留的成品。

## English

**One offline Android darkroom for snapshots, camera RAWs and photographed film.** Marvin built M Private Darkroom around his own photography workflow. Leica M9 CCD color was an early inspiration. The 40 original looks also draw on cinema, slides, silver-gelatin prints and early digital compacts.

### Install and edit your first frame

1. Download the ARM64 APK above and open it with your phone’s file manager. Android may prompt you to allow installation from that source. A v1.5.0 or v1.5.1 installation with the same signing certificate can be updated in place.
2. Tap **Import** and choose a familiar JPEG, PNG or supported camera RAW. Under **LUT → Built-in LUTs**, start with **CCD Classic** at 50%, or try **Silver Gelatin** for black and white.
3. Tap **Original** to compare and pinch to inspect detail. Try a little grain in **Advanced → Darkroom Texture**, then tap **Save Copy**. Choose JPEG or PNG and an output size. Copies appear in the **M Private Darkroom** album.

### Choose a tool for the photo

| What you want to do | Where to start |
| --- | --- |
| **Find a palette** | **LUT → Built-in LUTs** includes 40 original looks, 34 color and 6 monochrome, with adjustable strength. Try Natural 400, CCD Classic, Tungsten 500 or Silver Gelatin. **Load .cube** adds your own sRGB 3D LUT. The main editor also offers M9 Fast, High, Full and black-and-white development. Full includes daylight, overcast, warm light, as-captured color and temperature adjustment. |
| **Finish with texture** | **Advanced → Darkroom Texture** includes 13 controls and 12 recipes for grain, halation, highlight bloom, density, digital texture and paper response. Recipes can be copied or pasted as JSON. Color grain follows the main grain amount. In color, **Paper warmth** adds a warm cast independently. In monochrome, **Paper tone** ranges from −100 cool to +100 warm, with neutral gray at 0. Both work at zero Paper response. |
| **Correct lighting** | **Advanced → White Balance** offers as-shot when available, lighting presets, Kelvin input and a gray eyedropper. RAW uses sensor channel gains during development. JPEG and PNG use linear RGB correction. RAW support varies with camera model and compression. |
| **Fix framing and tone** | Use **Advanced** to crop, freely rotate or draw a line to straighten. Adjust exposure, highlights, shadows, blacks, midtones, whites, local contrast, sharpness and vignette. Drag the divider to resize the preview. **Depth & Bokeh** offers three on-device models, with a separate install for the large model. |
| **Resume an edit** | Undo steps from the editor or reopen a saved project in **History** while the original remains accessible. In **Settings**, choose English, Traditional Chinese, Simplified Chinese or Japanese, and toggle button icons. |

### Develop and export a roll

1. Photograph the negative with an evenly lit background and leave a clear unexposed edge in view. Open **Advanced → Film Scan** and choose a color or B&W negative.
2. Choose one of eight color film settings if needed. Use the magnified sampling view to select the unexposed film base away from perforations and reflections. This helps correct the orange mask. Set black and white points, temperature and tint.
3. For a roll photographed under the same setup, lock roll color, apply the development preset to multiple frames and export the batch. Failed frames can be retried separately.
4. **Save Copy** supports JPEG, PNG, decoded original resolution or custom dimensions. Keep the aspect ratio, crop, pad or stretch to fit. Device memory can limit large exports. Use the standard size if a large export fails.

### Clearing History in 1.5.3

Open **Advanced → Settings → Clear history**. Confirm to close the current edit and remove saved editing projects, settings for those projects, and thumbnails. Original photos, exported copies, imported LUTs and app settings are kept. Deleted edits cannot be restored, so save any finished copies you want to keep before confirming.

## 日本語

**スマホの写真も、カメラのRAWも、複写したネガも、ひとつの暗室で。** 「M プライベート暗室」は、Marvinが自分の写真を仕上げるために作ったAndroidアプリです。処理は端末内で完結します。Leica M9のCCDの色をきっかけに、映画やリバーサル、銀塩プリント、初期のコンパクトデジタルカメラを手がかりにした40種類のLUTも作りました。

### インストールと最初の一枚

1. 上のリンクからARM64版APKをダウンロードし、端末のファイル管理アプリで開きます。Androidが確認を表示した場合は、この提供元からのインストール設定を確認してください。同じ署名の1.5.0、1.5.1から上書きできます。
2. **読み込む**から、見慣れたJPEG、PNG、対応するカメラのRAWを開きます。**LUT → 内蔵LUT**で、まず**クラシックCCDを50%**で。白黒なら**銀塩モノクロ**も試せます。
3. **元画像**と見比べ、ピンチで拡大します。**詳細設定 → 暗室の質感**で粒子を少し足し、**コピーを保存**で形式とサイズを選びます。書き出した画像は**M Private Darkroom**のアルバムに入ります。

### 写真に合わせて使う機能

| やりたいこと | 操作 |
| --- | --- |
| **色調を選ぶ** | **LUT → 内蔵LUT**にはカラー34・モノクロ6、計40種類のオリジナルLUTがあり、適用量を調整できます。ナチュラル400、クラシックCCD、タングステン500、銀塩モノクロなど。sRGB写真向けの `.cube` も読み込めます。メイン画面ではM9の高速・高画質・フルとモノクロ現像を選べます。フルは太陽光、曇天、暖色光、撮影時の色と色温度調整に対応します。 |
| **質感を整える** | **詳細設定 → 暗室の質感**の13項目と12種類のレシピで、粒子、ハレーション、ハイライトのにじみ、濃度、デジタルの質感、印画紙の階調を調整できます。レシピのコピー・貼り付けにはJSONを使います。カラー粒子はベースの粒子量に連動します。カラーは**紙の暖かさ**で暖色寄りに調整できます。モノクロの**印画紙の色調**は−100で冷調、0で中性、+100で暖調です。どちらも印画紙の応答が0の状態で使えます。 |
| **照明による色かぶりを整える** | **詳細設定 → ホワイトバランス**で撮影時の設定、光源プリセット、K値、グレースポイトを使えます。RAWは現像時のチャンネルゲイン、JPEGとPNGはリニアRGBで補正します。RAWの対応は機種や圧縮方式によって異なります。 |
| **構図と明暗を整える** | **詳細設定**で切り抜き、自由回転、線を引く傾き補正、露出、明部、暗部、黒と白のレベル、中間調、局所コントラスト、シャープネス、周辺減光を調整できます。仕切りを上下に動かすとプレビューの大きさが変わります。被写界深度とぼけには3種類の端末内モデルがあり、大型モデルは別途導入します。 |
| **編集を続ける** | 操作の取り消しと、**編集履歴**からの再開に対応。再開には元画像へのアクセスが必要です。**設定**から言語とボタンのアイコン表示を切り替えられます。 |

### 複写したフィルムを現像する

1. 均一な光でネガを複写し、未露光の縁を少し残します。**詳細設定 → フィルムスキャン**でカラーまたは白黒ネガを選びます。
2. カラーネガでは8種類のフィルム設定を選べます。拡大表示で送り穴や反射を避けて縁を測り、フィルムベースとオレンジマスクを補正。黒点・白点、色温度、色かぶりも調整できます。
3. 同じ条件で複写した一巻は色補正を固定し、現像プリセットを複数コマに適用して一括書き出し。失敗したコマだけ再試行できます。
4. **コピーを保存**はJPEG・PNG、元画像のデコード解像度、指定サイズに対応します。比率維持、切り抜き、黒い余白、引き伸ばしを選べます。大きなサイズで失敗したときは標準サイズでお試しください。

### 1.5.3 の履歴消去

**詳細設定 → 設定 → 編集履歴を消去**を開きます。確認すると編集中の写真を閉じ、保存済みの編集履歴、編集内容、サムネイルを消去します。元画像、書き出した画像、読み込んだLUT、アプリ設定は残ります。消去した編集内容は戻せないため、残したい仕上がりは先に保存してください。

## Compatibility · 相容性 · 動作環境

- Android 10+ · ARM64 · `org.privatedarkroom.leicam` · version code 37
- Android build and desktop tests passed. Xperia 5 III on-device verification is pending. Android 編譯與桌面測試已通過，Xperia 5 III 實機驗證仍待完成。Androidのビルドとデスクトップテストは完了しています。Xperia 5 IIIでの実機確認は今後行います。
- APK SHA-256 `09f8355f1f7319cba9bc454b98c7b2971f5a4041b3048d4b86371d83e52c1b3c`
