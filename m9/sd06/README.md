# M Private Darkroom · M9 0.6 SD Only · Test 1

**[0.6 測試包 · Download test ZIP · テスト版をダウンロード](https://github.com/marvinsir/leica-m-darkroom/releases/download/m9-v0.6-test.1/M9-SD-Only-0.6-Test1.zip)** · [發布說明 / Release notes / リリースノート](https://github.com/marvinsir/leica-m-darkroom/releases/tag/m9-v0.6-test.1) · [SHA-256](https://github.com/marvinsir/leica-m-darkroom/releases/download/m9-v0.6-test.1/SHA256SUMS.txt)

[繁體中文](Guide-zh-Hant.md) · [English](Guide-en.md) · [日本語](Guide-ja.md) · [致謝 / Credits / 謝辞](CREDITS.md) · [Verification](verification.json)

**非官方測試版，M9 和 CCD M-E（Typ 220）均未真機驗證。** 刷寫失敗可能無法開機，也可能無法透過 SD 卡恢復。請勿用工作機測試。

**Unofficial. No physical body tested.** Update failure can prevent startup and SD recovery. Keep this off working cameras.

**非公式・実機未検証。** 更新に失敗すると、起動や SD カードからの復旧ができなくなるおそれがあります。普段お使いのカメラでのテストはお控えください。

## 換一種色彩，無須再刷一次固件

0.5 適合想保留內建 5207 和 800T 的人。0.6 保留同一套字體、翻譯與 Marvin 的 About 頁，把色彩選擇交給拍攝卡。連 CCD Classic 也放在卡上。相機仍保留日常成像需要的校正資料。

在電腦開啟 START.html，用自己的照片比較色彩，匯出一款到拍攝卡。也可以直接從 LOOKS 複製一個檔案。卡片根目錄只放一個 `M9LOOK.M9L`，和 DCIM 同一層。關機插卡，開機選 **Film simulation → Film look → SD**。選 Off 可關閉效果。更換色表前，等相機寫完照片並正常關機。

- CCD Classic · Forest Chrome · Amber Negative · Tokyo Night · Portrait 160 · Cinema 250 · Tungsten 500
- 機身只顯示 Off 和 SD。SD 代表偏好設定，缺檔或壞檔時仍可能顯示 SD，這時拍出的照片不套用外置色表。
- 一次開機只接受一款。不能熱插拔、在機身翻選七款或直接放入 .cube。手機版可另外使用 .cube。相機與螢幕預覽的顏色可能不同。
- 請先閱讀對應語言的安裝說明。測試包中的 FIRMWARE 和 LOOKS 分別用於更新卡與拍攝卡，請勿整包複製到卡上。

## What changed

The 0.5 interface remains. All five legacy film correction slots are cleared and their tone and matrix baselines neutralized. Sensor calibration stays in place. The menu offers Off or SD. A single validated 6,152-byte M9L1 file supplies 6,084 bytes of external correction data to JPEG and thumbnail processing. A 6,153-byte read buffer allows detection of an extra byte. One allocation is retained for queued shots after a valid load. Unmount disables the effect for subsequent shots. Power down before changing looks.

The update file is 9,555,428 bytes, the same size as 0.5. The PROCESS archive does not grow. Actual free RAM, write speed, full-resolution shooting, bursts, sleep and recovery on hardware remain unverified.

## SD カードで色を選ぶ

0.5 の書体、翻訳、Marvin の About 画面を引き継ぎました。5207 と 800T は非搭載で、CCD Classic もカードから読み込みます。撮影用カードの最上位に M9LOOK.M9L を一つだけ置きます。電源を入れて Film simulation → Film look → SD を選んでください。SD 表示は設定値です。ファイルが欠けていたり破損していたりすると、効果はかかりません。色の変更は書き込みが終わってから電源を切って行います。

## Verification · 模擬驗證 · 検証結果

| Test | Observed result |
|---|---|
| [Update and captures](https://github.com/marvinsir/leica-m-darkroom/actions/runs/52059555766) | The simulated updater went from 0.5 to 0.6 and separately from 0.6 to stock 1.216. Both matched the target partitions and reached the menu. Other starting versions were not checked. |
| Virtual FAT32 | Seven accepted payloads matched in memory. Missing, short, long, damaged and unsupported Silver files were rejected. |
| Synthetic chart | Five DNG + JPEG shots had identical decoded DNG sensor samples. Off, missing and damaged matched in both thumbnail and decoded JPEG pixels. CCD Classic and Tokyo Night each produced distinct results. Only 1280 × 864 JPEG was tested end to end. |
| [BF547 unit tests](https://github.com/marvinsir/leica-m-darkroom/actions/runs/52059861303) | Seven JPEG encodes matched the arithmetic model byte for byte. Separate simulated detach, pending frame, monochrome and stale setting checks used controlled inputs. |
| [Host model and offline viewer](https://github.com/marvinsir/leica-m-darkroom/actions/runs/52059745188) | 43,064 single-bit file mutations rejected by the host model. Seven exact exports and 28,672 RGB comparisons passed in Chromium. |

The checks cover synthetic input. They cannot establish physical compatibility, recovery on a failed update or photographic colour accuracy. The DNG comparison covers raw samples only. Embedded previews can differ.

## Reproduce

From the [repository](https://github.com/marvinsir/leica-m-darkroom/tree/main/m9/sd06) root, run `python3 m9/sd06/prepare.py colors` with Python 3.10+ to generate the standalone selector and seven folders. See [the pinned build workflow](https://github.com/marvinsir/leica-m-darkroom/blob/51309d18a55d04b00951e83b1824b5142e6a3482/.github/workflows/m9-sd06.yml) for exact firmware inputs and simulator steps. The file digests and run IDs are recorded in verification.json.

M9-3_006.UPD · SHA-256  
`6811ff4927cdfe4c88660173bdfab7794da29fe0bcb28e632fd881be13b4f1a5`
