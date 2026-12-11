# ai-research

研究 AI 的筆記和實驗。這個儲存庫從最底層的電路開始，
一路寫到 AI 的歷史、數學、論文和實驗，目標是把每個概念都留下來，
以後回來看還能接得上。

## 從哪裡開始讀

建議照這個順序讀，剛好是從硬體到 AI 的順序：

1. [電路結構與數位邏輯結構](notes/circuit-digital-logic.md) — 電晶體、邏輯閘、加法器、正反器
2. [AI 的進化史](notes/ai-history.md) — 從 1950 年圖靈測試到現在的多模態、Agent、邊緣 AI
3. [學習路線圖](notes/learning-roadmap.md) — 接下來可以往哪裡走，例如 YOLO 船隻辨識、Thor 邊緣部署

## 結構

```
ai-research/
├── README.md                  # 這個檔案：總覽、閱讀順序、規則
├── notes/
│   ├── README.md              # 筆記總目錄
│   ├── ai-history.md          # AI 進化史：故事、圖片、程式碼、數學、論文
│   ├── circuit-digital-logic.md  # 電路與數位邏輯：圖、真值表、公式
│   ├── learning-roadmap.md    # 學習路線圖：下一階段的計畫
│   ├── humanoid-gen1.md       # 第一代人形人工智能半成品的建造紀錄
│   └── images/                # 筆記用的圖
│       ├── 01-1950s.webp ~ 04-2012-2016.webp   # AI 進化史第 1–4 段的插圖
│       └── *.svg               # 電路圖（向量圖，文字和符號不會糊）
├── experiments/
│   └── README.md              # 實驗規則：一個實驗一個資料夾
└── data/
    └── README.md              # 資料規則：大檔案不要放進來
```

## 筆記一覽

| 筆記 | 內容 | 狀態 |
| --- | --- | --- |
| [ai-history.md](notes/ai-history.md) | AI 進化史，6 個時期 | 已完成，第 5、6 段的圖片待補 |
| [circuit-digital-logic.md](notes/circuit-digital-logic.md) | 電路、邏輯閘、加法器、正反器 | 已完成，5 張圖都有 |
| [learning-roadmap.md](notes/learning-roadmap.md) | 學習路線圖 | 草稿，方向待確認 |
| [humanoid-gen1.md](notes/humanoid-gen1.md) | 第一代人形人工智能半成品 | 半成品，照片和進度已記錄，細節待確認 |

## 寫筆記的規則

- 一個主題一個檔案，檔名用英文加底線，例如 `yolo-ship-detection.md`。
- 每篇筆記的結構盡量一致：先講概念，再給圖或表格，
  有程式碼就放範例，有公式就寫數學，有來源就列論文。
- 圖片放在 `notes/images/`，AI 進化史的插圖用 `01-`、`02-` 開頭編號，
  電路圖用英文名稱加 `.svg`，例如 `logic-gates.svg`。
- 大檔案不要放進 GitHub，資料只放來源、取得方式和處理步驟的說明。

## 實驗的規則

1. 實驗程式放在 `experiments/`，一個實驗一個資料夾。
2. 每個實驗資料夾裡放程式碼和簡短的 README，說明目的、怎麼跑、結果是什麼。
3. 需要用到的模型和套件，記錄在實驗資料夾的 README 裡。
