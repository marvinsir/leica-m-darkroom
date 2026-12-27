# M9 で撮ってスマホで仕上げる

[繁體中文](https://github.com/marvinsir/leica-m-darkroom/blob/main/m9/sd07/Guide-zh-Hant.md) · [English](https://github.com/marvinsir/leica-m-darkroom/blob/main/m9/sd07/Guide-en.md) · [日本語](https://github.com/marvinsir/leica-m-darkroom/blob/main/m9/sd07/Guide-ja.md)

[M9 0.7 Test 1 ZIP](https://github.com/marvinsir/leica-m-darkroom/releases/download/m9-v0.7-test.1/M9-SD-Only-0.7-Test1.zip) · [Android 1.6.1 APK](https://github.com/marvinsir/leica-m-darkroom/releases/download/v1.6.1/M-Private-Darkroom-1.6.1-arm64.apk) · [SHA-256](https://github.com/marvinsir/leica-m-darkroom/releases/download/m9-v0.7-test.1/SHA256SUMS.txt)

**まずはスマホで色を試したい方へ。** Android 版なら、カメラを更新せずにスマホの写真や対応する RAW を現像できます。M9 で前回選んだ色のまま撮り始めたい方には、0.7 のテスト版を用意しました。内蔵の 5207 や 800T がお好みなら、0.5 をそのままお使いください。

## 最初の一枚におすすめの設定

カラー、sRGB、DNG + JPEG Fine を選び、粒状感と日付の写し込みはオフにします。昼間の街歩きには CCD、日が暮れたら TYO がおすすめです。比べるときは、構図、露出、ホワイトバランスを固定して、まず Off で一枚。普段のスナップなら、ホワイトバランスはオートでも楽しめます。

## シーン別のおすすめ

| 表示 | 色 | おすすめの場面 |
| --- | --- | --- |
| **Off** | — | 色を比べるときの基準に |
| **CCD** | CCD Classic | 晴れた日の街角。赤い看板や日陰の壁に |
| **FRST** | Forest Chrome | 木漏れ日や、奥行きのある緑に |
| **AMBR** | Amber Negative | 夕日が髪を照らす逆光のポートレートに |
| **TYO** | Tokyo Night | ネオン街や、照明の色が混ざるバーのカウンターに |
| **P160** | Portrait 160 | 窓辺の人物、頬に当たる柔らかな光に |
| **C250** | Cinema 250 | 日中の街並みや、青みを帯びた影に |
| **T500** | Tungsten 500 | 白熱灯の下の木目や、琥珀色のウイスキーに |

## スマホで仕上げるには

1. Android 10 以降の ARM64 端末に [M プライベート暗室 1.6.1](https://github.com/marvinsir/leica-m-darkroom/releases/download/v1.6.1/M-Private-Darkroom-1.6.1-arm64.apk) をインストールします。M アイコンをタップしてビルド 40 を確認してください。編集履歴やお気に入りは引き継がれないので、旧版は残しておきましょう。
2. カードリーダーで写真をスマホにコピーし、「読み込む」をタップします。撮って出しの JPEG の色を生かすなら「現像 → 元の色」から始めて、明るさや構図を整えます。色を一から作りたいときは、対応する DNG を別に開き、「現像」の高速モードで M9 風の色を試してみてください。
3. 40 種類のオリジナル LUT を見比べたり、手持ちの 3D LUT（`.cube`）を読み込んだりできます。写真を長押しして元の画像と比べ、最後に「コピーを保存」を選びます。カメラとスマホでは仕上がりに差が出ることがあります。

スマホに移すのは写真だけです。付属の `M9BANK.M9B` はカメラの撮影用カードに入れてください。

## カメラの更新と色の切り替え

> **0.7 Test 1**　非公式・実機未検証です。対象は Leica M9 と CCD 搭載の M-E（Typ 220）に限ります。M9-P、M Monochrom、M-E（Typ 240）は対象外です。更新に失敗すると起動も SD カードからの復旧もできなくなるおそれがあります。普段お使いのカメラでのテストはお控えください。

1. 機種・更新前のバージョン・SHA256SUMS.txt を確認し、純正 1.216 と手順書を用意します。シミュレーターでの更新元は 0.6 です。写真をバックアップし、初期化に備えて設定やファイル番号を記録してください。
2. リスクを承知の上でテストする場合は、満充電のバッテリーと、バックアップ後にカメラで初期化した予備のカードをお使いください。FIRMWARE 内の M9-3_007.UPD だけを名前を変えずにカードの最上位に置きます。安全に取り外し、電源を切った本体に挿入して底蓋を閉めます。電源を入れて3秒以上待ちます。残量警告が出た場合や確認画面が出ない場合は中止してください。更新中は再起動の指示が出るまで電源を切ったりカードを抜いたりしないでください。
3. About で Unofficial 0.7 を確認します。書き込みが終わったら電源を切り、更新ファイルのない別の撮影用カードを用意します。SHOOTING 内の **M9BANK.M9B** を、名前を変えずに DCIM と同じ階層にコピーします。
4. カードを入れて起動し、**MENU → Film simulation → Film look** でダイヤルを回し、SET で決定します。旧版の SD 設定が残っている場合は P160 に相当するため、更新後は一度ご確認ください。通常どおり電源を切れば、次回も選んだ色で撮れます。色を変えるときは同じ項目を開きます。解除は **Off** です。

**クイック操作**　撮影待機中に DELETE を押し続けます。初期配置で EV が選ばれていれば、左キーを一度押すと Film look に移ります。ダイヤルで色を選んでから DELETE を離してください。次回も最後に使った項目が開きます。再生中は画像を削除するボタンなので、必ず撮影待機中に操作してください。

シミュレーター画面

![Film look · CCD](https://raw.githubusercontent.com/marvinsir/leica-m-darkroom/m9-v0.7-test.1/m9/sd07/MENU/MENU1.png) ![DELETE · Tokyo Night](https://raw.githubusercontent.com/marvinsir/leica-m-darkroom/m9-v0.7-test.1/m9/sd07/MENU/RECALL.png)

## 設定の記憶と動作確認

まず TYO で撮影し、記録が終わったら電源を切ります。もう一度電源を入れ、設定を変えずに撮影してください。次は電源を入れたまま CCD に切り替えます。カラー、sRGB、DNG + JPEG で露出とホワイトバランスを固定し、JPEG、サムネイル、RAW データと書き込み時間を比べます。フリーズや画像の破損があれば中止してください。

表示は設定値です。ファイルがない場合、内容や並び順に誤りがある場合、メモリーを確保できない場合は、全色が無効になります。カードを確認してから再起動してください。通電中の抜き差しは避けてください。付属のファイル専用で、0.6 の M9LOOK.M9L と .cube は使えません。5207、800T は非搭載です。T500 は Tungsten 500 です。モノクロには適用されません。

ライカ純正ファームウェアの更新手順（参考）
https://leica-camera.com/sites/default/files/Instruction%20Firmware%20Update%20M8_M9_MM_ME_en_0.pdf

[Android](https://github.com/marvinsir/leica-m-darkroom/tree/main/docs/v1.6.1) · [0.5 · 5207 / 800T](https://github.com/marvinsir/leica-m-darkroom/releases/tag/m9-v0.5-test.1) · [0.7 Test 1](https://github.com/marvinsir/leica-m-darkroom/releases/tag/m9-v0.7-test.1) · [12 tests](https://github.com/marvinsir/leica-m-darkroom/actions/runs/52157879445) · [Credits](https://github.com/marvinsir/leica-m-darkroom/blob/main/m9/sd07/CREDITS.md)
