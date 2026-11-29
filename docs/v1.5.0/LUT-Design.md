# Original Film Collection v2.1 · 原創色表設計 · オリジナルLUTの設計

[Version overview / 版本介紹 / バージョン紹介](README.md) · [Feature guide / 功能指南 / 機能ガイド](Feature-Guide.md)

[English](#english) · [繁體中文](#繁體中文) · [日本語](#日本語)

## English

I wanted a set of starting points for the photographs I actually make. A portrait by a window, a neon sign across a wet street, and a black-and-white frame each invite a different decision about contrast and color. The collection has **40 profiles in nine families**, including **34 color and six monochrome**. It draws on the look of CCD photographs, color negatives, slides, cinema frames, early digital compacts, prints and silver-gelatin photographs. These are independently designed interpretations.

- **Build the tone first.** Eight control points set the shadow toe, midtone contrast and highlight shoulder. A shape-preserving interpolation joins them. Portrait 160 opens the shadows and softens the highlights. Hard Silver sets a deeper black with more contrast.
- **Tune color by hue and tone.** Six hue regions have their own hue and saturation adjustments. Shadows, midtones and highlights can carry different tints, and a soft limit keeps extreme RGB values inside the output range. CCD Classic gives reds more weight and holds back greens. Tungsten 500 pairs cool shadows with amber light. For black and white, the RGB channel mix determines how colors translate into gray before the tone curve.
- **Keep color and surface separate.** The sRGB-to-sRGB LUT is a 33 × 33 × 33 RGB table created from those parameters. It applies the same mapping to the same input color. Grain, halation, bloom and paper response are rendered separately, so a look can be paired with different finishes. Develop RAW first, and convert camera Log footage to a suitable display color space before using these photo LUTs.

The tables were generated without external LUT inputs. Validation checked finite, in-range entries, monotonic gray ramps, grayscale channel equality for monochrome profiles, and trilinear interpolation against the design function. The profiles describe creative renderings. The color comes from design parameters and visual references. Calibration against measured samples from particular stocks or camera bodies falls outside this collection.

## 繁體中文

我想做一套能用在自己日常照片上的起點。窗邊人像、雨後街頭的霓虹、黑白底片，各自有適合的反差和色彩。這套色表共 **9 個系列、40 款**，其中 **34 款彩色、6 款黑白**。靈感來自 CCD 照片、彩色負片、反轉片、電影畫格、早期小型數位相機、印相和銀鹽黑白照片，色調參數由本專案自行設計。

- **先有明暗，再決定色彩。** 用八個控制點定義暗部、中間調反差和高光過渡，再用保留曲線形狀的內插連接。柔膚人像保留較明亮的暗部和柔和高光；高反差黑白則讓黑位更深、明暗差更大。
- **按色相和亮度分開調。** 六個色相區域各自調整色相與飽和度，陰影、中間調與高光可有不同色偏，接近色域邊界時以平滑的曲線限制 RGB。經典 CCD 強化紅色、收斂綠色；鎢絲電影讓陰影偏冷、燈光偏琥珀。黑白色表則以不同 RGB 權重，把各種顏色轉成灰階後再套影調曲線。
- **把色彩和質感分開。** 色表是依這些參數生成的 **33 × 33 × 33** sRGB 對 sRGB 三維查找表。相同輸入色得到相同輸出色；顆粒、光暈、柔光和相紙響應在另一個階段處理。同一款色表可以配不同質感。RAW 要先顯影，相機 Log 也要先轉到適合顯示的色彩空間。

生成過程未使用外部 LUT。已檢查表格數值範圍、灰階明度遞增、黑白色表的三通道一致性，以及三線性內插與生成函數的誤差。這些色調來自設計參數與視覺觀察，對應的是創作方向；專案未以指定相機或底片的實測資料校準。

## 日本語

ふだん撮っている写真に合わせて、仕上げの出発点を選べるようにしたいと思いました。窓辺の人物、雨上がりのネオン、白黒の一コマ。それぞれに合うコントラストや色の置き方があります。コレクションは**9シリーズ・全40種類（カラー34、モノクロ6）**。CCDの色、カラーネガ、リバーサル、映画、初期のコンパクトデジタルカメラ、プリント、銀塩モノクロを手がかりに、独自のパラメーターで設計しました。

- **先に階調を決める。** 暗部、中間調のコントラスト、ハイライトの肩を8つの制御点で定義し、形状を保つ補間でつなぎます。ポートレート160は暗部を開いてハイライトを柔らかく、ハードシルバーは黒を深くして明暗差を強めます。
- **色相と明るさごとに色を整える。** 六つの色相領域を個別に調整し、暗部・中間調・明部にそれぞれ色を加えられます。色域の端では値をなだらかに抑えます。クラシックCCDは赤に深みを出して緑を抑え、タングステン500は冷たい暗部と琥珀色の照明を組み合わせます。モノクロではRGBの混合比で各色の灰色への写り方を決めてから、階調カーブを適用します。
- **色調と質感を別々に仕上げる。** パラメーターから、sRGB入出力の**33 × 33 × 33**の3D LUTを生成しました。同じ入力色には同じ変換がかかります。粒子、ハレーション、にじみ、印画紙の階調は別工程なので、同じ色調に違う質感を組み合わせられます。RAWは先に現像し、カメラLogは表示用の色空間に変換してから使います。

生成に外部LUTは使用していません。テーブルの値域、グレーランプの単調性、モノクロのRGB一致、三線形補間と生成関数との誤差を検証しました。各色調は写真を見ながら組み立てた表現で、特定のカメラやフィルムの実測値による校正は行っていません。
