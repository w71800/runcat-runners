# RunCat Runners

[English](README.md)

為 macOS 的 [RunCat Neo](https://github.com/runcat-dev/RunCatNeo) 製作的原創動物動畫。

## 美洲鷸 American Woodcock

以美洲鷸特有的搖擺步態為靈感，將雙腳交替踏步、著地、身體下壓與恢復高度編成循環動畫。不做跳躍，而是保留牠一頓一頓向前走的特色。

**第一次使用推薦極慢速版**，較能呈現美洲鷸悠閒的步行節奏。

| 動畫預覽 | 版本 | 下載 |
| --- | --- | --- |
| ![極慢速版](runners/american-woodcock/previews/american-woodcock-very-slow.gif) | 原版畫風 · 極慢速（24 幀） | [ZIP](runners/american-woodcock/downloads/american-woodcock-very-slow.zip?raw=true) |
| ![像素版](runners/american-woodcock/previews/american-woodcock-pixel.gif) | 像素版 · 極慢速（24 幀） | [ZIP](runners/american-woodcock/downloads/american-woodcock-pixel.zip?raw=true) |
| ![繪本版](runners/american-woodcock/previews/american-woodcock-storybook.gif) | 繪本版 · 極慢速（24 幀） | [ZIP](runners/american-woodcock/downloads/american-woodcock-storybook.zip?raw=true) |

預覽放大四倍，使用固定展示速度。實際速度仍會依 RunCat Neo 與 CPU 負載變化。

## 安裝

1. 從表格下載想要的版本 ZIP，不需解壓縮。
2. 開啟 RunCat Neo，找到自訂 Runner 的匯入功能。
3. 選擇該 ZIP，再啟用匯入的 Runner。

此系列適用於 RunCat Neo 的自訂 Runner ZIP 格式，不需要修改主程式。

## 動畫規格

- 66 × 36 px、透明背景、非交錯掃描 PNG。
- 每個完整步態循環共有八種姿勢，每隻腳四個動作。
- 極慢速：每個姿勢重複 3 次，共 24 幀。
- 像素與繪本版共用原步態分鏡，像素版為 33 × 18 邏輯像素放大兩倍。

## 原始素材與建置

[原始素材](runners/american-woodcock/source/) 包含三種畫風各八張可編輯 SVG 與對應的 PNG，標準輸出以 PNG 為準。各版本名稱、作者、速度與尺寸可在 [runner.json](runners/american-woodcock/runner.json) 調整。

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
