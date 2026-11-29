# M Private Darkroom v1.5.0 · 正式版 · 正式リリース

[English](#english) · [繁體中文](#繁體中文) · [日本語](#日本語)

**[Download the Android APK / 下載 Android 正式版 / Android版をダウンロード](https://github.com/marvinsir/leica-m-darkroom/releases/download/v1.5.0/M-Private-Darkroom-1.5.0-arm64.apk)** · Android 10+ · ARM64

[Three-language posters / 三語海報 / 3言語ポスター](https://github.com/marvinsir/leica-m-darkroom/tree/main/docs/v1.5.0) · [Feature guide / 功能指南 / 機能ガイド](https://github.com/marvinsir/leica-m-darkroom/wiki/v1.5.0-Features) · [LUT design / 色表設計理念 / LUTの設計](https://github.com/marvinsir/leica-m-darkroom/wiki/Original-Film-LUT-Design)

## English

### An Android darkroom for the photographs you already have

Take a picture by the window, a JPEG from a walk, a camera RAW, or a negative you copied with your phone. Bring it into **M Private Darkroom** and decide where to take the color and how much texture the frame needs. The edits run on the device, from preview to export.

I’m Marvin, an independent developer and longtime film photographer. I love the reds and shadow detail in Leica M9 CCD photographs, and I enjoy the small decisions that come after the shutter. How cold should the street feel? How warm should the window light be? The app grew from wanting a place to make those decisions on a phone.

| What you want to do | Where to begin |
| --- | --- |
| **Find a color palette** | Under **LUT → Built-in LUTs** there are **40 original looks**, 34 in color and six in monochrome. Try Natural 400 for everyday scenes, CCD Classic for fuller reds, Tungsten 500 for mixed lighting, or Silver Gelatin for neutral black and white. You can dial back the strength and import your own sRGB `.cube` files. |
| **Make the finish your own** | **Advanced → Darkroom Texture** has **13 controls and 12 recipes**. Add fine grain, let bright lights bloom, introduce a little red halation, or shape the print with density and paper response. Texture is adjusted independently of your color palette. Save edits with History, step back with Undo, or copy recipe JSON for reuse. |
| **Develop a negative or RAW** | With photographed color or B&W negatives, sample an unexposed edge and set black and white points. Lock the color across frames copied in the same setup, then apply and export in a batch. For supported camera RAWs, use the camera white balance when available or set it with a preset, Kelvin input or the gray eyedropper. JPEG and PNG can be corrected too. |
| **Finish a photo for sharing** | Crop, rotate or straighten. Adjust shadows, highlights, contrast and detail, or try depth-based bokeh. Pinch to inspect the texture, compare with Original and save a JPEG or PNG copy at the source resolution or a custom size. |

**Start with one photo.** Import a favorite frame, choose **CCD Classic at 50%** or **Silver Gelatin** and compare it with **Original**. If it suits the picture, add a little grain in **Darkroom Texture** and save a copy. To see colored grain, raise the main grain amount first and zoom in.

The original LUTs are independently designed sRGB-to-sRGB grades inspired by film, small digital cameras and darkroom prints. The project uses its own curves and color parameters. The app supports English, Traditional Chinese, Simplified Chinese and Japanese.

## 繁體中文

### 給手邊那些照片，一間手機暗房

相簿裡有一張窗邊人像、一張散步時拍的 JPEG、一份相機 RAW，或者一格用手機翻拍的底片？把它帶進 **M 私人暗房**，就能慢慢決定陰影留多少細節、燈光有多暖，再看看這張照片適不適合加一點顆粒。從預覽到輸出，影像都在手機上離線處理。

我是 Marvin，獨立開發這款 App，也拍了很多年底片。我一直喜歡 Leica M9 CCD 照片裡的紅色和陰影層次，也喜歡按完快門之後慢慢調照片的過程。這款 App 就從這個念頭開始。

| 你想做的事 | 從哪裡開始 |
| --- | --- |
| **找到適合這張照片的色調** | 在 **LUT → 內建色表** 選用 **40 款原創底片色表**，其中 34 款彩色、6 款黑白。日常照片可試自然負片，想讓紅色更濃可試經典 CCD，夜間混合光可試鎢絲電影，黑白可從銀鹽黑白開始。強度可調，也能載入自訂 sRGB `.cube`。 |
| **把顆粒和光影調成自己喜歡的樣子** | **進階 → 暗房質感** 提供 **13 項調整與 12 款配方**。能調底片顆粒、紅色光暈、亮部柔光、密度、數位質感和相紙響應。選好色表後可單獨調質感。編修會進歷史圖庫，可以逐步復原，也能用 JSON 分享配方。 |
| **顯影相機 RAW，或把翻拍負片轉成正像** | 彩色與黑白負片都可處理。在未曝光的片邊取樣片基，接著調黑點和白點。同一翻拍條件可鎖住整卷色彩，再批次顯影和輸出。支援的相機 RAW 可取用拍攝時白平衡，也能手動選光源、輸入 K 值或用灰點滴管。JPEG 和 PNG 也能校正。 |
| **修好構圖和光影，再存一份成品** | 支援裁切、自由旋轉、拉正、陰影、亮部、對比、細節及景深散景。可以雙指放大檢查質感、切回原圖對照，再以原片解碼尺寸或自訂尺寸儲存 JPEG／PNG 副本。 |

**第一次可以這樣玩。** 挑一張喜歡的照片，試 **經典 CCD 50%** 或 **銀鹽黑白**，點 **原圖** 看差異。想加顆粒，再到 **進階 → 暗房質感** 微調。彩色顆粒會跟著底片顆粒的強度變化，先調高底片顆粒，放大看會更清楚。

原創色表用自己的影調曲線和色彩參數設計，從底片、早期小型數位相機與相紙印相找靈感，輸入和輸出皆為 sRGB。App 介面支援繁體中文、簡體中文、英文與日文。

## 日本語

### 手元の写真を、スマートフォンの暗室で

窓辺で撮った一枚、散歩のJPEG、カメラのRAW、スマホで複写したネガ。**M プライベート暗室**に読み込んで、暗部にどこまで階調を残すか、光の暖かさをどう出すか、粒子感を足すかを一枚ずつ試せます。プレビューから書き出しまで、処理は端末内で完結します。

開発したMarvinです。長くフィルムで撮ってきました。Leica M9のCCDで撮った写真の赤や暗部の階調が好きで、シャッターを切ったあとの写真をじっくり仕上げる時間も好きです。そんな作業をスマートフォンで続けたくて、このアプリを作りました。

| やりたいこと | 使い方 |
| --- | --- |
| **写真に合う色調を探す** | **LUT → 内蔵LUT**には**40種類のオリジナルLUT**（カラー34種類、モノクロ6種類）があります。普段の写真にはナチュラル400、赤を深くしたいときはクラシックCCD、光源の混じる夜にはタングステン500、白黒には銀塩モノクロが出発点になります。適用量を調整でき、sRGB向けの外部 `.cube` も読み込めます。 |
| **粒子や光のにじみを調整する** | **詳細設定 → 暗室の質感**には**13項目の調整と12種類のレシピ**があります。色調を選んだあと、粒子、ハレーション、ハイライトのにじみ、濃度、デジタルの質感、印画紙の階調を調整できます。編集内容は履歴に残り、一つずつ取り消せます。レシピの共有にはJSONを使えます。 |
| **RAWや複写したネガを現像する** | カラーと白黒のネガをポジに変換できます。未露光の縁からフィルムベースを測り、黒点と白点を調整。同じ条件で複写した一巻の色を固定し、まとめて現像・書き出しできます。対応RAWは撮影時のホワイトバランスのほか、光源プリセット、K値、グレースポイトでも調整できます。JPEGとPNGにも対応します。 |
| **構図を整えて写真を保存する** | 切り抜き、自由回転、傾き補正、シャドウ・ハイライト・コントラスト・ディテールの調整、深度を使ったぼけに対応します。ピンチで細部を見て、元画像と比較し、元のデコード解像度や指定サイズでJPEG・PNGのコピーを保存できます。 |

**最初は一枚から。** 好きな写真を読み込み、**クラシックCCDを50%**か**銀塩モノクロ**を試し、**元画像**と見比べてみてください。粒子を足すなら**暗室の質感**へ。カラー粒子を確認するときは、ベースの粒子量を上げて拡大すると違いが見やすくなります。

オリジナルLUTはフィルム、初期のコンパクトデジタルカメラ、印画紙を手がかりに、独自の階調カーブと色のパラメーターで設計しています。入出力はsRGBです。英語・繁体字中国語・簡体字中国語・日本語に対応します。

## Build and compatibility / 安裝與驗證 / インストールと検証

- **Android 10+ · ARM64.** The v1.5.0 APK uses the v1.4.20 signing certificate. 同簽章版本可覆蓋安裝。v1.4.20と同じ署名証明書で、同じ署名のビルドから上書きできます。
- This release uses the existing v1.5.0 APK. Desktop validation passed. Xperia 5 III performance and large exports await device testing. 正式版沿用原有 APK，桌面測試已通過，Xperia 5 III 實機效能與大尺寸輸出仍待驗證。既存のAPKを使用しています。デスクトップでの検証は済んでおり、Xperia 5 IIIでの性能と大きなサイズでの書き出しは実機確認待ちです。
- APK SHA-256: `5dbc13e6a52b7bba14e1c659a34db8278aa88ea1d070332ad421a63125fb6ba4`
