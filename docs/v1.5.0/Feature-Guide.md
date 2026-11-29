# v1.5.0 Feature Guide · 功能指南 · 機能ガイド

[Version overview / 版本介紹 / バージョン紹介](README.md) · [LUT design / 色表設計 / LUTの設計](LUT-Design.md)

[English](#english) · [繁體中文](#繁體中文) · [日本語](#日本語)

## English

1. **Import and balance the photo.** Open supported RAW, JPEG or PNG. In **Advanced → White Balance**, use the camera setting when available, a lighting preset, Kelvin input or the gray eyedropper. RAW applies sensor-channel gains during development. JPEG and PNG use an RGB correction.
2. **Choose a look.** In **LUT → Built-in LUTs**, browse **Original Film Collection** and set the strength. Try CCD Classic for denser reds and restrained greens, Portrait 160 for softer transitions, Tungsten 500 for cool shadows under mixed light or Silver Gelatin for neutral monochrome. **Load .cube** accepts an external 3D LUT intended for sRGB photos.
3. **Adjust the texture.** In **Advanced → Darkroom Texture**, start with a recipe or adjust the 13 controls. Grain amount, size and color control the grain. Halation, bloom, their radii and a shared highlight threshold control the response to bright light. Density, digital texture and pixel size, paper response and paper warmth shape the finish. Color grain depends on the base grain amount and is disabled for monochrome development. Pinch to inspect the texture.
4. **Reuse your settings.** Copy or paste recipe JSON to share supported settings. The recipe contains the original collection LUT selection and texture settings. Custom LUT files and unrelated edits travel separately. The current project retains texture edits in History and supports Undo. Use a texture-only recipe during negative development.
5. **Develop a roll.** In **Advanced → Film Scan**, choose a color or B&W negative and sample an unexposed strip for the film base. For color, choose one of eight stock settings, adjust black and white points, temperature and tint, then lock color across frames photographed under the same setup. Save a development preset, batch-apply it and export the roll.
6. **Finish and export.** Crop or straighten, adjust light, tone and detail, or use one of the three depth model options for bokeh. Compare with **Original** and save a JPEG or PNG copy at the decoded source resolution or a custom size. The GPU-assisted preview can fall back to the CPU. Texture export uses the CPU. The PNG encoder writes rendered rows, while decoding and some edits still use full image buffers.

The ARM64 build targets Android 10 and later, with English, Traditional Chinese, Simplified Chinese and Japanese interfaces. Desktop tests covered LUTs, recipe history, undo, RAW white balance, PNG encoding and the GLES shader. Xperia 5 III performance and large exports await device testing.

## 繁體中文

1. **匯入並校正。** 開啟支援的 RAW、JPEG 或 PNG。在 **進階 → 白平衡** 可用相機拍攝設定、光源預設、自訂 K 值或灰點滴管。RAW 在顯影階段調整感光元件通道增益，JPEG／PNG 則以 RGB 校正。
2. **選原創色表。** 在 **LUT → 內建色表** 找到 **原創底片色彩**，再微調強度。經典 CCD 有較濃的紅色和收斂的綠色，柔膚人像的調子較柔和，鎢絲電影適合冷暖混合光，銀鹽黑白則保留中性灰階。用 **載入 .cube** 匯入適用於 sRGB 的外部 3D LUT。
3. **調整暗房質感。** 在 **進階 → 暗房質感** 選配方，或手動調整 13 個參數。顆粒有強度、尺寸、色彩；紅色光暈與亮部柔光各有強度和半徑，並共用亮部閾值；也可調底片密度、數位質感與像素尺寸、相紙響應與紙基暖度。彩色顆粒隨底片顆粒強度變化，黑白顯影會關閉彩色顆粒。可雙指放大檢視。
4. **重複使用配方。** 複製或貼上配方 JSON，可傳遞原創系列的色表選擇與質感設定。自訂色表檔案及其他編修設定需另行管理。質感調整會存入歷史圖庫並可逐步復原。負片顯影適合使用只含質感的配方。
5. **顯影一卷底片。** 在 **進階 → 底片掃描** 選擇彩色或黑白負片，取樣未曝光的片邊。彩色負片有八款片種設定，可調黑點、白點、色溫和色偏。同一翻拍條件下可鎖定同卷色彩，儲存顯影預設後批次套用及輸出。
6. **整理畫面並輸出。** 可裁切拉正、調光影與細節，或從三種景深模型選擇散景效果。切換 **原圖** 比較，並以原片解碼尺寸或自訂尺寸存成 JPEG／PNG。預覽可使用 GPU，必要時改由 CPU 處理。質感匯出由 CPU 計算，PNG 編碼逐列寫入已渲染的像素。解碼和部分編修仍需完整影像緩衝。

此版面向 Android 10 以上的 ARM64 裝置，介面支援英文、繁體中文、簡體中文和日文。桌面端已測過 LUT、配方歷史與復原、RAW 白平衡、PNG 編碼與 GLES 著色器。Xperia 5 III 效能和大尺寸輸出仍待實機驗證。

## 日本語

1. **読み込みと色合わせ。** 対応するRAW、JPEG、PNGを開きます。**詳細設定 → ホワイトバランス**で、対応RAWの撮影時設定、光源プリセット、色温度の数値入力、グレースポイトを選べます。RAWでは現像時のチャンネルゲインを、JPEG・PNGではRGBのホワイトバランスを調整します。
2. **LUTを選ぶ。** **LUT → 内蔵LUT**の**オリジナルフィルム**から色調を選び、適用量を調整します。深い赤が特徴のクラシックCCD、穏やかな階調のポートレート160、混合光に合うタングステン500、ニュートラルな銀塩モノクロなどがあります。**.cubeを読み込む**からsRGB写真用の外部3D LUTも追加できます。
3. **質感を整える。** **詳細設定 → 暗室の質感**でレシピを選ぶか、13項目を手動で調整します。粒子は量・サイズ・色、ハレーションとにじみはそれぞれ強さと半径を設定でき、ハイライトのしきい値を共有します。さらにフィルム濃度、デジタルの質感とピクセルサイズ、印画紙の階調と暖かさを調整できます。カラー粒子の強さはベースの粒子量に連動し、モノクロ現像時は無効です。細部はピンチ操作で拡大できます。
4. **レシピを再利用する。** JSONをコピー・ペーストすると、オリジナルコレクションのLUT選択と質感設定を共有できます。外部LUTファイルやその他の補正は個別に管理します。質感の変更は履歴に残り、一つずつ取り消せます。ネガ現像では質感のみのレシピを使います。
5. **ネガを現像する。** **詳細設定 → フィルムスキャン**でカラーまたは白黒ネガを選び、未露光の縁からフィルムベースを採取します。カラーネガには8種類のフィルム設定があり、黒点・白点・色温度・色かぶりを調整できます。同じ条件で複写した一巻は色補正を固定し、現像設定をまとめて適用して書き出せます。
6. **仕上げと書き出し。** トリミング、傾き、光や階調、ディテールを整え、必要に応じて3種類の深度モデルからぼけ表現を選びます。元画像と比較して、元のデコード解像度または指定サイズでJPEG・PNGのコピーを保存します。プレビューはGPUを使い、必要に応じてCPUに切り替わります。書き出し時の質感処理はCPUで行い、PNGエンコーダーは描画済みの画素を行ごとに書き込みます。

Android 10以降のARM64端末向けで、英語・繁体字中国語・簡体字中国語・日本語に対応します。LUT、レシピの履歴と取り消し、RAWのホワイトバランス、PNGエンコードとGLESシェーダーはデスクトップで検証済みです。Xperia 5 IIIでの動作速度と大きなサイズでの書き出しは実機確認待ちです。
