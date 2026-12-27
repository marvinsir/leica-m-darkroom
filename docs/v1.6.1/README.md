# M Private Darkroom 1.6.1 · M 私人暗房 · M プライベート暗室

[Android APK](https://github.com/marvinsir/leica-m-darkroom/releases/download/v1.6.1/M-Private-Darkroom-1.6.1-arm64.apk) · [Source ZIP](https://github.com/marvinsir/leica-m-darkroom/releases/download/v1.6.1/M-Private-Darkroom-1.6.1-source.zip) · [GitHub Release](https://github.com/marvinsir/leica-m-darkroom/releases/tag/v1.6.1) · [Wiki](https://github.com/marvinsir/leica-m-darkroom/wiki/v1.6.1-Guide)

[English](#english) · [繁體中文](#繁體中文) · [日本語](#日本語) · [Release notes · 更新說明 · 更新内容](Release-Notes.md)

**[M9 0.7 + Android · 拍攝與後製 · Camera to phone · 撮影から現像まで](https://github.com/marvinsir/leica-m-darkroom/releases/tag/m9-v0.7-test.1)**　[繁體中文](https://github.com/marvinsir/leica-m-darkroom/blob/main/m9/sd07/Guide-zh-Hant.md) · [English](https://github.com/marvinsir/leica-m-darkroom/blob/main/m9/sd07/Guide-en.md) · [日本語](https://github.com/marvinsir/leica-m-darkroom/blob/main/m9/sd07/Guide-ja.md)

| English | 繁體中文 | 日本語 |
| --- | --- | --- |
| [<img src="Poster-en.jpg" width="260" alt="English poster">](Poster-en.jpg) | [<img src="Poster-zh-TW.jpg" width="260" alt="繁體中文海報">](Poster-zh-TW.jpg) | [<img src="Poster-ja.jpg" width="260" alt="日本語ポスター">](Poster-ja.jpg) |

## 繁體中文

**M 私人暗房是免費、無廣告的 Android 離線修圖工具。** 你可以在手機上顯影相機 RAW，為相簿裡的照片調色，或把翻拍的底片轉成正像。介面支援繁體中文、簡體中文、英文和日文。

### 第一次安裝或從舊版換過來

在 Android 10 以上的 ARM64 裝置下載上方的 **Android APK**，開啟檔案並按照系統提示安裝。點編輯器上方的 M 圖示，確認版本為 **1.6.1 · 40**。設定裡可以切換語言和按鈕圖示。

**已經裝了舊版？請先保留。** 1.6.1 使用新的套件名稱和簽章，可與 1.5.3、1.6.0 並存。歷史專案、收藏、設定和自訂 LUT 各自獨立。想保留舊作品，請在舊版先儲存副本。匯出的成品可以重新匯入，無法還原先前的編輯步驟。若圖示仍顯示 Preview，請確認開啟的是哪個版本。

### 第一次修圖

1. 點「匯入」，選一張 JPEG、PNG 或支援的 RAW。建議先試一張有膚色和窗光的照片，方便觀察白平衡和亮部。
2. 在「顯影」選「快速」，試試以 Leica M9 CCD 色彩為靈感的本機模型。想保留原色，可以從「原色」開始，或切換到黑白。
3. 到「調整」修正白平衡、拉直畫面，稍微降低亮部。長按照片比較原圖，點「儲存副本」選擇輸出尺寸。之後可從「歷史圖庫」繼續編輯。

### 1.6.1 的新工作區

- **橫屏與大螢幕**　在寬度足夠時，左側顯示照片，右側放工具。拖曳分隔線改變比例，雙擊復位。上下、左右各自記憶比例。旋轉或改變視窗尺寸時，可以接著編輯目前照片。工具名稱超出畫面時，左右滑動選單。
- **摺疊螢幕**　裝置回報有效的轉軸位置時，介面會沿轉軸分開，並固定分隔線。半開平放時，上方看照片，下方操作。也可在「設定 → 工作區配置」選「桌面模式」「上下排列」或「左右分欄」。視窗太窄時會回到上下排列。
- **讀直方圖**　在「設定 → 直方圖」選亮度或 RGB，預設僅大螢幕顯示。輕點圖表就能切換。試著調整曝光，看亮部是否集中在最右側。圖表取樣自目前的預覽影像，無法直接判斷 RAW 感光元件是否過曝。
- **挑選與輸出**　大螢幕能以多欄比較 LUT，歷史圖庫也會依寬度調整。存檔時一般選「保持比例」。要填滿指定尺寸可用「裁切填滿」，也能「補黑邊」保留整張畫面。「拉伸填滿」可能改變物體比例。
- **外接鍵盤**　Ctrl+O 匯入，Ctrl+S 開啟輸出尺寸，Ctrl+Z 復原，Ctrl+Shift+Z 或 Ctrl+Y 重做。

### 五個工作區還能做什麼

- **顯影與調整**　快速模式適合試色，高畫質和完整模式適合細看。RAW 可選拍攝時白平衡、光源預設、輸入 K 值或使用灰點滴管。JPEG 和 PNG 透過像素校色。影調可分開控制黑位、中間調、白位及局部反差。
- **LUT**　用自己的照片比較 40 款原創色表，或載入自訂 3D `.cube`。可收藏、查看最近使用的色表。先試著降低強度，再決定是否套用。內建 M9 日光色表強度固定。
- **暗房**　先選擇顆粒大小，再增加顆粒量。試試光暈、柔光、景深或數位質感。彩色的紙基暖度與黑白的相紙色調，即使相紙反應為零也能調整。
- **底片**　先用均勻背光翻拍，保留一小段未曝光片邊。彩色負片可選片種、取樣片基校正橙罩、鎖定同卷色彩，再調影調並批次套用。建議同一卷保持翻拍光源和曝光一致。黑白負片可直接調整黑白點。正片用「原色」開啟即可。
- **手勢與回退**　單點全螢幕、雙擊放大或復位、雙指縮放。拖動分隔條改變預覽大小，雙擊恢復預設。一般滑桿可點數字精調，雙擊名稱重設。頂部箭頭逐步復原和重做，切換照片後不保留上張的回退步驟。

## English

**M Private Darkroom is a free, ad-free Android photo editor that works offline.** Develop camera RAW files, grade a phone photo or turn a photographed negative into a positive. The interface supports English, Traditional Chinese, Simplified Chinese and Japanese.

### Install or switch from an older version

On an ARM64 device running Android 10 or later, download **Android APK** above. Open the file and follow Android’s installation prompts. Tap the M icon in the editor to check for **1.6.1 · Build 40**. You can change the language and button icons in Settings.

**Keep earlier versions installed if you need their projects.** A new application ID and signing key let 1.6.1 coexist with 1.5.3 and 1.6.0. History, favorites, preferences and imported LUTs stay with each app. Use Save Copy in the old app to preserve finished images. You can import these copies into 1.6.1, but they have no editable steps. If you see Preview, check which icon you opened.

### Your first photograph

1. Tap **Import** and choose a JPEG, PNG or supported RAW file. A portrait near a window makes it easy to judge skin tones and highlight detail.
2. In **Develop**, try **FAST** for an M9-inspired rendering. The model runs on your phone. Choose Original to keep the starting colors, or try monochrome.
3. Open **Adjust**, check white balance and straighten the frame. Pull back the highlights a little. Hold the photo to see the original. Choose **Save Copy** to set the output size. Return to **History** to continue editing later.

### What changes on a wider screen

- **Landscape and tablets.** With enough space, your photo sits on the left and controls sit on the right. Drag the divider to adjust the split. Double-tap to reset it. Stacked and side-by-side layouts remember their own proportions. Rotate or resize the window to keep working on your photo. Swipe the tool row to reach more options.
- **Foldables.** When the device reports a separating fold, the divider follows it and stays fixed. In tabletop posture, the preview sits above the controls. You can also choose **Settings → Workspace layout → Tabletop**, Top and bottom or Side by side. Narrow windows fall back to a stacked layout.
- **Read the histogram.** Choose Luminance or RGB in **Settings → Histogram**, then tap the graph to switch. It defaults to large screens only. Change exposure and watch whether bright tones pile up at the right edge. The graph samples the preview, so it cannot establish whether sensor data clipped.
- **Browse and export.** Wide screens show multiple LUT columns and a wider History grid. For a first export, choose Keep Ratio. Crop to Fill trims the edges. Black Borders keeps the whole frame. Stretch to Fill can change the shape of your subject.
- **Keyboard.** Ctrl+O opens a photo, Ctrl+S opens export sizing, Ctrl+Z undoes an edit and Ctrl+Shift+Z or Ctrl+Y redoes it.

### Explore the five workspaces

- **Develop and Adjust** Try the higher-quality modes after a quick first pass. For RAW, start with the camera’s white balance, select a light source, enter Kelvin or sample a neutral gray. JPEG and PNG corrections work on rendered pixels. Shape blacks, midtones, whites and local contrast separately.
- **LUT** Compare 40 original looks on your photo or import a 3D `.cube` file. Star a favorite or return to a recent look. Try reducing the strength before applying it. The built-in M9 daylight LUT has fixed strength.
- **Darkroom** Pick a grain size, then bring up the amount. Explore halation, bloom, depth and digital texture. Color paper warmth and monochrome paper tone work even with paper response at zero.
- **Film** Photograph a negative against even backlighting, including a strip of unexposed film. For color, select a stock, sample the film base to compensate for the orange mask, lock the roll balance and tune the levels. Apply the settings to frames copied under the same light and exposure. For monochrome, set black and white points directly. For slides, use Original.
- **Gestures** Tap for full screen, double-tap to zoom or reset, and pinch to change magnification. Drag the divider to resize the preview or double-tap to reset. Tap a slider value for precise entry. Use the top arrows to undo and redo steps on the current photo.

## 日本語

**M プライベート暗室は、無料・広告なしで使えるAndroid用の写真編集アプリです。** カメラのRAW現像も、スマホ写真の色調整も、複写したネガの反転も、すべてオフラインで行えます。日本語、英語、繁体字中国語、簡体字中国語に対応しています。

### インストールと旧版からの移行

Android 10以降のARM64端末で、上の **Android APK** をダウンロードします。ファイルを開き、画面の案内に沿ってインストールしてください。編集画面のMアイコンをタップすると、**1.6.1・ビルド40** と確認できます。言語とボタンのアイコンは「設定」で変更できます。

**編集中の写真がある方は、旧版を残しておいてください。** アプリIDと署名鍵が変わり、1.5.3や1.6.0と併用できます。編集履歴、お気に入り、設定、読み込んだLUTは引き継がれません。旧版で「コピーを保存」しておくと、仕上がった写真を新版で開けます。編集手順は旧版に残ります。Previewと表示される場合は、開いたアプリのバージョンをご確認ください。

### 最初の一枚を仕上げる

1. 「読み込む」からJPEG、PNG、または対応するRAWファイルを選びます。窓辺で撮ったポートレートなら、肌の色や明るい部分の階調を見比べやすくなります。
2. 「現像」で、まずは高速モードを試してみてください。端末内のモデルで、ライカM9のCCDを思わせる色に仕上げます。撮影時の色を生かすなら「元の色」、光と影に注目するならモノクロもおすすめです。
3. 「調整」でホワイトバランスや傾きを整え、ハイライトを少し抑えます。写真を長押しして元の画像と見比べ、「コピーを保存」で出力サイズを選びます。続きは「編集履歴」から再開できます。

### 1.6.1で広がる作業スペース

- **横画面とタブレット**　画面に余裕があれば、左に写真、右にツールが並びます。仕切りをドラッグして表示幅を変え、ダブルタップで元に戻せます。分割の比率は上下・左右で別々に記憶します。画面を回転しても、同じ写真の編集を続けられます。ツールが見つからないときはメニューを横にスワイプしてください。
- **折りたたみ端末**　端末から折り目の位置を取得できる場合は、仕切りをそこに固定します。半開きで机に置くと、上に写真、下に操作パネルが表示されます。「設定 → 画面レイアウト」から「テーブルトップ」「上下に分割」「左右に分割」も選べます。幅が狭いときは上下に並びます。
- **ヒストグラム**　初期設定では大画面のときだけ表示されます。「設定 → ヒストグラム」で輝度かRGBを選び、グラフをタップして切り替えます。露出を変えながら、右端に明るい部分が集中していないか見てみてください。プレビューを集計したグラフなので、RAWデータの白飛びを直接判定することはできません。
- **一覧と保存**　大画面ではLUTを複数列で見比べられ、編集履歴も画面幅に合わせて並びます。保存時はまず「比率を維持」をお試しください。指定サイズに合わせるなら「切り抜き」、全体を残すなら「黒い余白」を選びます。「引き伸ばし」では被写体の形が変わることがあります。
- **外付けキーボード**　Ctrl+Oで読み込み、Ctrl+Sで出力サイズの設定、Ctrl+Zで取り消し、Ctrl+Shift+ZまたはCtrl+Yでやり直しができます。

### 5つの作業スペース

- **現像・調整**　色の方向が決まったら高画質モードも試してみましょう。RAWでは撮影時のホワイトバランスのほか、光源別のプリセット、色温度の数値入力、グレースポイトが使えます。JPEGとPNGは画像の色を補正します。暗部、中間調、明部、局所コントラストも個別に調整できます。
- **LUT**　自分の写真で40種類のオリジナルLUTを比較できます。手持ちの3D LUT（.cube）の読み込み、お気に入り登録、履歴にも対応。内蔵のM9日光LUTは強度が固定されています。
- **暗室**　粒子の大きさを決めてから量を足してみてください。ハレーション、柔らかな光のにじみ、ボケ、デジタルの質感も調整できます。印画紙の効果をゼロにしても、カラーの紙の暖かみやモノクロの印画紙の色調を変えられます。
- **フィルム**　均一な光で、未露光の縁を少し残してネガを複写します。カラーネガは銘柄を選び、縁をサンプリングしてオレンジマスクを補正。同じ光源と露出で複写したコマには、色調を固定して一括適用できます。モノクロネガは黒点と白点を手動で調整できます。ポジは「元の色」で開いてください。
- **操作のヒント**　タップで全画面、ダブルタップで拡大とリセット、ピンチで倍率を調整できます。仕切りをドラッグしてプレビューの広さを変更し、ダブルタップで元に戻せます。数値をタップすると直接入力できます。上部の矢印で、編集中の一枚の操作を元に戻したり、やり直したりできます。

---

**Android 10+ · ARM64 · 1.6.1 (40)** · `org.privatedarkroom.mdarkroom`

[Report an issue · 回報問題 · 不具合を報告](https://github.com/marvinsir/leica-m-darkroom/issues) · [LUT design · 色表設計 · LUTの設計](https://github.com/marvinsir/leica-m-darkroom/wiki/Original-Film-LUT-Design) · [Checksums](https://github.com/marvinsir/leica-m-darkroom/blob/main/docs/v1.6.1/SHA256SUMS.txt)

Independent project by Marvin. No affiliation with Leica Camera AG. The posters use a generated street scene and a simulated Android interface. · Marvin 獨立開發，與 Leica Camera AG 無關。海報採用生成式街景和模擬裝置畫面。 · Marvinによる個人開発で、Leica Camera AGとは関係ありません。ポスターの街並みは生成画像、操作画面はシミュレーションです。
