# RunCat Runners

[English](README.md)

為 macOS 的 [RunCat Neo](https://github.com/runcat-dev/RunCatNeo) 製作的原創動物動畫。

## 美洲鷸 American Woodcock

以美洲鷸特有的搖擺步態為靈感，將雙腳交替踏步、著地、身體下壓與恢復高度編成循環動畫。不做跳躍，而是保留牠一頓一頓向前走的特色。

**依喜好選擇畫風。** 經典、圓潤地面、像素與繪本版加入腳掌同步的移動地面；官方 Gallery 圓潤版保留原動畫。

| 動畫預覽 | 版本 | 下載 |
| --- | --- | --- |
| ![原版流暢版](runners/american-woodcock/previews/american-woodcock-classic-smooth.gif) | 經典版 · 緊湊地面（16 幀） | [ZIP](runners/american-woodcock/downloads/american-woodcock-classic-smooth.zip?raw=true) |
| ![圓潤流暢版](runners/american-woodcock/previews/american-woodcock-rounded.gif) | 圓潤版 · 官方 Gallery（16 幀） | [ZIP](runners/american-woodcock/downloads/american-woodcock-rounded.zip?raw=true) |
| ![圓潤地面版](runners/american-woodcock/previews/american-woodcock-rounded-ground.gif) | 圓潤版 · 地面同步（16 幀） | [ZIP](runners/american-woodcock/downloads/american-woodcock-rounded-ground.zip?raw=true) |
| ![像素版](runners/american-woodcock/previews/american-woodcock-pixel.gif) | 像素版 · 緊湊地面（16 幀） | [ZIP](runners/american-woodcock/downloads/american-woodcock-pixel.zip?raw=true) |
| ![繪本版](runners/american-woodcock/previews/american-woodcock-storybook.gif) | 繪本版 · 緊湊地面（16 幀） | [ZIP](runners/american-woodcock/downloads/american-woodcock-storybook.zip?raw=true) |

預覽放大四倍，使用固定展示速度。實際速度仍會依 RunCat Neo 與 CPU 負載變化。

## 安裝

1. 從表格下載想要的版本 ZIP，不需解壓縮。
2. 開啟 RunCat Neo，找到自訂 Runner 的匯入功能。
3. 選擇該 ZIP，再啟用匯入的 Runner。

此系列適用於 RunCat Neo 的自訂 Runner ZIP 格式，不需要修改主程式。

## 動畫規格

- 透明背景、非交錯掃描 PNG：經典版 65 × 36、像素版 62 × 36、繪本版 65 × 36、兩款圓潤版 68 × 36 px。
- 五款皆有 16 個獨立姿勢，每隻腳八個動作。
- 經典、圓潤地面、像素與繪本版的著地腳掌會與地面同步向後移動。
- 像素版使用 31 × 18 邏輯像素格放大兩倍。

## 原始素材與建置

[原始素材](runners/american-woodcock/source/) 包含五款現行動畫的可編輯 SVG 與對應 PNG（舊原版 8 幀素材也保留於 source/classic），標準輸出以 PNG 為準。各版本名稱、作者、速度與尺寸可在 [runner.json](runners/american-woodcock/runner.json) 調整。

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python scripts/build.py
python scripts/build.py --check
```

發布、增加 Runner 與維護素材的方式見 [PUBLISHING.md](PUBLISHING.md)。

## 製作與授權

由專案維護者提出步態設計、動作方向並反覆調整，使用 ChatGPT 輔助插畫與封裝。所有 Runner 使用原創插畫呈現步態，不含影片截圖。

採用 [Apache License 2.0](LICENSE) 授權。本專案為非官方 Runner 集合，並非 RunCat 開發團隊維護。
