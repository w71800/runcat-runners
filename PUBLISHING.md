# 個人 GitHub Repo 發布指南

此資料夾是可直接初始化成 Git repository 的完整發布素材，建議 repo 名稱為 `runcat-runners`。如果只打算整理美洲鷸，也可以自行命名成 `runcat-woodcock`。

## 1. 發布前先確認

- [ ] 編輯 `runners/american-woodcock/runner.json` 的 `author`，改成你希望公開顯示的署名（例如自己的名稱與 GitHub ID）。這個值會由建置器寫入各款 ZIP。
- [ ] 保留 README 的 AI 輔助製作說明，若有需要可補充你的創作資訊。
- [ ] 本包預先放入建議的 Apache-2.0 授權與 README 授權段落，以利日後與官方 Gallery 相容。公開前確認願意按這個授權分享程式與插畫、具備相應權利；如暫未決定，先保持 Repo 為私人，並在公開前選定授權、同步 README 與 LICENSE。這個發布包本身沒有替你建立或公開任何 GitHub Repo。
- [ ] 在 Mac 上逐一匯入四款 ZIP，實際確認顯示名稱、外觀、深淺色選單列、動畫速度及彼此是否可共存。本包自動驗證的是檔案完整性與圖像規格，沒有代替你完成 macOS 實機測試。
- [ ] 執行建置與驗證（若變更作者或任何素材，務必重建）。

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python scripts/build.py
python scripts/build.py --check
```

## 2. 建立 Repo

在 GitHub 建立一個空的 repo，先不要讓 GitHub 初始化 README、LICENSE 或 .gitignore，因為這些檔案已經準備好。

在解壓縮外層發布包後，開啟其中的 `runcat-runners` 資料夾，在該資料夾下執行：

```sh
git init -b main
git add .
git commit -m "Add American Woodcock runner collection"
git remote add origin https://github.com/YOUR_GITHUB_ID/runcat-runners.git
git push -u origin main
```

把 `YOUR_GITHUB_ID` 和 repo 名稱換成自己的實際資料。如果已經有 Repo，可將此資料夾內的檔案複製到既有 repo 根目錄、檢查變更後再 commit 與 push，不須重複初始化。

推送後根目錄的英文 README 會作為 GitHub 專案首頁，並連結到繁體中文 README。驗證所有 GIF 及下載連結正常。確認授權、署名和實機測試之後，再將 Repo 設為 Public。

## 3. 建議發布下一個 GitHub Release

建議版本號：`v1.1.0`，標題：`American Woodcock — Smooth Walk Cycle`。

在 GitHub 的 Releases 選擇 Draft a new release，從 main 建立 `v1.1.0` tag，使用 `RELEASE_NOTES.md` 的內容，並上傳以下資料夾中的四個 ZIP：

`runners/american-woodcock/downloads/`

如果已經安裝並登入 GitHub CLI，也可先建立草稿：

```sh
gh release create v1.1.0 runners/american-woodcock/downloads/*.zip \
  --target main \
  --title "American Woodcock — Smooth Walk Cycle" \
  --notes-file RELEASE_NOTES.md \
  --draft
```

最後到 GitHub 檢查草稿，確認四個附件都在，再按發布。以後每次更新可使用新 tag 與新 release，舊版仍然保留。

## 4. 檔案如何運作

```text
runcat-runners/
├── README.md
├── README.zh-Hant.md
├── LICENSE
├── PUBLISHING.md
├── RELEASE_NOTES.md
├── requirements.txt
├── scripts/
│   └── build.py
└── runners/
    └── american-woodcock/
        ├── runner.json
        ├── source/
        │   ├── classic/          # 舊原版原稿
        │   ├── classic-smooth/
        │   ├── rounded/
        │   ├── pixel/
        │   └── storybook/
        ├── downloads/
        └── previews/
```

- `source/<style>/pose-N.svg` 是可編輯的圖形原稿；`pose-N.png` 是經確認的最終影格。原版流暢與圓潤各 16 張，像素與繪本各 8 張，按 pose-0 起遞增排列。保留 source/classic 舊原版素材。
- 預覽 GIF 以及下載 ZIP 均由建置程式根據最終 PNG 產生。SVG 原稿若有改動，需自行匯出該 edition 對應尺寸的 RGBA 非交錯 PNG，確認透明背景後覆蓋相應 PNG，再執行建置。原版流暢及繪本 SVG 為四倍畫布；圓潤 SVG 使用 68 × 36 畫布，像素 SVG 使用 66 × 36 畫布。請依最終解析度匯出。
- `runner.json` 的 `repeat` 決定每個動作在 ZIP 中占多少個影格。各 edition 可用 `unique_poses` 覆蓋全域姿勢數，並用 `width` 覆蓋全域寬度。原版流暢與圓潤為 16 × 1；像素與繪本為 8 × 3（24 幀）。預覽使用固定的 180 ms 基準時間乘以重複倍數，不代表實際 CPU 播放速度。
- `downloads/` 放使用者可直接匯入的個別 Runner ZIP；`previews/` 放 README 展示用 GIF；請將兩者一併 commit 讓 GitHub 首頁可直接使用。
- `python scripts/build.py --check` 不修改檔案，會檢查 ZIP 內部檔名與順序、CRC、PNG 是否符合尺寸與透明背景、檔案是否與相應標準素材完全相同、metadata 與 GIF 動畫時序。

## 5. 新增其他動物

在 `runners/` 新增新的小寫連字號 ID 資料夾，參考現有 runner.json 設定對應的色彩素材、版本與語言名稱，建立 `source/<style>/pose-N.png` 及可選的 SVG。更新 README 兩種語言的展示與下載連結，再跑建置和驗證。現有建置器支援 36 px 高的彩色、透明 RGBA Runner；其他素材格式可按需要擴充。

## 6. 日後貢獻官方 Gallery

個人 repo 不必限制不同畫風或速度，官方 repo 則是精選集合。建議從個人 repo 選出具代表性的一個版本，按照最新的 [RunnerGallery CONTRIBUTING.md](https://github.com/runcat-dev/RunnerGallery/blob/main/CONTRIBUTING.md) 另行準備個別 PNG、metadata.json、36 px 高的等時長 APNG preview.png、manifest 修改，再依規範提交 PR。不要直接將本 repo 或整個發布包提交給官方。
