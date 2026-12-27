# M9 0.5 · Camera Test 1

[理念 · Philosophy · コンセプト](Philosophy.md) · [Release](https://github.com/marvinsir/leica-m-darkroom/releases/tag/m9-v0.5-test.1) · [繁體中文](Guide-zh-Hant.md) · [English](Guide-en.md) · [日本語](Guide-ja.md) · [Credits](CREDITS.md)

**非官方測試版，實機未驗證。Unofficial. Physical cameras untested. 非公式・実機未検証。**

![About screen captured in the BF547 emulator](About.png)

|繁體中文|English|日本語|
|---|---|---|
|[![繁體中文](M9-05-zh-Hant.jpg)](M9-05-zh-Hant.jpg)|[![English](M9-05-en.jpg)](M9-05-en.jpg)|[![日本語](M9-05-ja.jpg)](M9-05-ja.jpg)|

[Photo © Andrew Xu · CC BY-SA 2.0](CREDITS.md)

## Reproduce the localized build

Use the exact inputs and commands in the [build workflow](../../.github/workflows/m9-test05.yml). First produce the pinned 0.1 localization. Pass it with `--translated` alongside the pinned upstream v1.4, original 1.216 and Android 1.6.0 source files. The standalone font-only comparison omits the flag and has a different digest. Only the localized build is packaged.

The [binary report](report.json) and [simulator run](https://github.com/marvinsir/leica-m-darkroom/actions/runs/52056508469) cover the distributed build. Changes from LiJianle v1.4 are restricted to both fonts, translations and About data in BF547. PROCESS remains 4,193,892 bytes with 412 bytes to its boundary. The SD research build is separate. Do not put SD look files on an update card.
