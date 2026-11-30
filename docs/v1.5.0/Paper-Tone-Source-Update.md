# Black-and-white paper tone · 黑白相紙色調 · モノクロ印画紙の色調

**Source update / 原始碼更新 / ソース更新** · Based on v1.5.0

[Source patch / 原始碼補丁 / ソースパッチ](monochrome-paper-tone.patch) · [v1.5.0 release / 正式版 / 正式リリース](https://github.com/marvinsir/leica-m-darkroom/releases/tag/v1.5.0)

## English

In this source update, open a monochrome development and go to **Advanced → Darkroom Texture → Paper tone (cool to warm)**. Move left for a cooler blue tone, leave it at **0** for neutral grayscale, or move right for a warmer tone. The signed range is **−100 to +100**. The effect is strongest in the midtones and tapers toward pure black and white. It works with **Paper response** at zero. The existing color-mode **Paper warmth** control keeps its original behavior.

The tone is stored with the project and in newly copied recipe JSON when adjusted. Older recipes default to 0 and keep their original rendering. A recipe with an adjusted monochrome tone requires a build that includes this patch.

## 繁體中文

在這次原始碼更新中，選擇黑白顯影，再開啟 **進階 → 暗房質感 → 相紙色調**。範圍是 **−100 至 +100**。左側偏冷藍，**0** 保持中性灰階，右側偏暖。色調在中間調較明顯，往純黑與純白逐漸淡出。「相紙響應」設為 0 也能使用。彩色模式的「紙基暖度」沿用原有設定。

調整會存入專案和新複製的配方 JSON。舊配方預設為 0，既有影像保持原樣。含有新相紙色調的配方需使用已套用此補丁的 App。

## 日本語

今回のソース更新では、モノクロ現像を選び、**詳細設定 → 暗室の質感 → 印画紙の色調**を開きます。範囲は **−100〜+100**。左に動かすと青みのある冷調、**0** では無彩色、右に動かすと暖調になります。効果は中間調で強く、黒と白に近づくほど弱まります。印画紙の応答が0でも使えます。カラーモードの「紙の暖かさ」は従来どおりです。

設定は編集プロジェクトと新しくコピーするレシピJSONに保存されます。以前のレシピは0として読み込まれ、従来の仕上がりを保ちます。調色済みのレシピは、このパッチを含むビルドでお使いください。

## Apply and verify / 套用與驗證 / 適用と検証

From the root of the **v1.5.0 Android source tree** (the directory containing `app/` and `build-apk.sh`):

```sh
git apply --check /path/to/monochrome-paper-tone.patch
git apply /path/to/monochrome-paper-tone.patch
bash test/texture/run.sh
```

Android resources compiled and linked, and Java compiled through D8. The desktop texture suite passed 83 checks, plus streaming PNG and eight in-place render checks. Desktop GLES and CPU matched on the cold, neutral, and warm grayscale test. Phone testing is pending.

The v1.5.0 release APK predates this patch. 此補丁更新的是原始碼。GitHub 目前的 v1.5.0 APK 尚未包含此功能。現在のv1.5.0 APKは、パッチ適用前のビルドです。
