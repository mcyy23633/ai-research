# ai-research

> 從電晶體到人形 AI 的研究筆記與實驗。

![內容](https://img.shields.io/badge/內容-AI%20研究筆記-blue)
![語言](https://img.shields.io/badge/語言-繁體中文-green)
![狀態](https://img.shields.io/badge/狀態-持續更新中-orange)

## 影片：AI 進化史（60 秒）


https://github.com/user-attachments/assets/38dd72e5-bb03-45b1-9f40-8859da8808d9




六個時期各 10 秒，中文旁白，直接在上面按播放就能看。影片檔案在 [videos/ai-history-video.mp4](videos/ai-history-video.mp4)。

## 這是什麼

這是我研究 AI 的筆記和實驗，目標是從最底層一路做到人形人工智能：

- **底層**：電路結構、數位邏輯，從電晶體、邏輯閘到加法器、正反器。
- **歷史**：AI 從 1950 年圖靈測試到現在的進化史，每個時期都有故事、程式碼、數學和論文。
- **動手做**：第一代人形人工智能半成品的建造紀錄，以及未來的實驗。

長遠目標是開發世界上最強的人形人工智能，能像人一樣行動、理解和做事。

## 精選內容

| 內容 | 一句話介紹 |
| --- | --- |
| [AI 的進化史](notes/ai-history.md) | 6 個時期：從圖靈測試、專家系統、類神經網路、深度學習、Transformer 到現在的多模態、Agent、邊緣 AI，每段都有範例程式碼、數學公式和論文出處 |
| [電路結構與數位邏輯結構](notes/circuit-digital-logic.md) | 馮紐曼架構、邏輯閘、半加器、全加器、D 型正反器，5 張自己畫的 SVG 電路圖加真值表 |
| [第一代人形人工智能](notes/humanoid-gen1.md) | 自己做的 3D 列印上半身人形機器人半成品：牛仔帽、胸前平板、人臉偵測已經在跑 |
| [學習路線圖](notes/learning-roadmap.md) | 接下來的方向：YOLO 船隻辨識、Thor 邊緣部署、語言模型與 Agent |

## 閱讀順序

第一次進來，建議照這個順序讀，剛好是從硬體到 AI 的順序：

1. [電路結構與數位邏輯結構](notes/circuit-digital-logic.md) — 電晶體、邏輯閘、加法器、正反器
2. [AI 的進化史](notes/ai-history.md) — 從 1950 年圖靈測試到現在的多模態、Agent、邊緣 AI
3. [第一代人形人工智能](notes/humanoid-gen1.md) — 動手做的半成品長什麼樣子、已經會什麼
4. [學習路線圖](notes/learning-roadmap.md) — 接下來可以往哪裡走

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
│   ├── exoskeleton-dual-mode.md  # 雙模式外骨骼計畫：穿戴式復健外骨骼／獨立人形 AI 助理
│   ├── computer-vision/       # 電腦視覺：MATLAB、樹莓派 TensorFlow、OpenCV 筆記
│   │   ├── README.md          # 電腦視覺筆記索引
│   │   ├── matlab-*.md        # MATLAB 追蹤、分割
│   │   ├── raspberry-pi-tensorflow-object-detection.md
│   │   └── opencv/            # OpenCV 筆記 55 則
│   ├── raspberry-pi/          # 樹莓派筆記 94 則
│   │   ├── README.md          # 樹莓派筆記索引
│   │   ├── docker.md          # Docker 安裝
│   │   ├── setup-basics.md    # 系統安裝、設定
│   │   ├── hardware-specs.md  # Pi 規格、版本比較
│   │   ├── gpio-peripherals.md # GPIO、馬達、LCD
│   │   ├── ai-voice-assistant.md # AI 語音助理
│   │   ├── pwnagotchi-security.md # Pwnagotchi、Tor
│   │   ├── linux-commands.md  # Linux 指令速查
│   │   ├── software-packages.md # 軟體套件清單
│   │   └── resources.md       # 教學連結
│   ├── thesis/              # 碩士論文筆記 91 則
│   │   ├── README.md          # 碩士論文筆記索引
│   │   ├── yolo-models.md     # YOLO 模型、評估指標、資料增強
│   │   ├── ais-data.md        # AIS 資料、船隻資料
│   │   ├── tensorflow.md      # TensorFlow 筆記
│   │   ├── thesis-writing.md  # 論文本文、架構、研究所歷程
│   │   └── ai-theory.md       # 本地端模型、AI 模型網站
│   └── images/                # 筆記用的圖
│       ├── 01-1950s.webp ~ 04-2012-2016.webp   # AI 進化史第 1–4 段的插圖
│       └── *.svg               # 電路圖（向量圖，文字和符號不會糊）
├── videos/
│   ├── ai-history-video.mp4   # AI 進化史 60 秒影片（中文旁白）
│   └── ai-smart-glasses-2024-03.mp4   # 已搬到 ai-smart-glasses 儲存庫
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
| [exoskeleton-dual-mode.md](notes/exoskeleton-dual-mode.md) | 雙模式外骨骼計畫：穿戴式復健外骨骼／獨立人形 AI 助理 | 計畫階段 |
| [ai-smart-glasses.md](https://github.com/mcyy23633/ai-smart-glasses/blob/main/notes/ai-smart-glasses.md) | AI 智慧型眼鏡 | 已搬到獨立儲存庫 [ai-smart-glasses](https://github.com/mcyy23633/ai-smart-glasses) |
| [computer-vision/README.md](notes/computer-vision/README.md) | 電腦視覺（2019–2020 部落格搬遷） | MATLAB 追蹤、分割、樹莓派 TensorFlow 物件檢測 |
| [computer-vision/opencv/README.md](notes/computer-vision/opencv/README.md) | OpenCV 筆記 55 則（2018–2024） | 讀寫影像、特徵偵測、雙目測距、機器學習、樹莓派 |
| [raspberry-pi/README.md](notes/raspberry-pi/README.md) | 樹莓派筆記 94 則（2017–2024） | Docker、GPIO、Linux 指令、套件清單 |
| [thesis/README.md](notes/thesis/README.md) | 碩士論文筆記 91 則（2016–2024） | YOLO 模型、AIS 資料、TensorFlow、論文寫作 |
| [ai-history-video.mp4](videos/ai-history-video.mp4) | AI 進化史 60 秒影片 | 已上傳，中文旁白 |
| [ai-smart-glasses-2024-03.mp4](https://github.com/mcyy23633/ai-smart-glasses/blob/main/videos/ai-smart-glasses-2024-03.mp4) | AI 智慧型眼鏡 49 秒展示影片 | 已搬到 [ai-smart-glasses](https://github.com/mcyy23633/ai-smart-glasses) 儲存庫 |

## 進行中

- [ ] AI 進化史第 5、6 段的插圖（2017–2022 語言模型時代、2023–現在的多模態／Agent／邊緣 AI）
- [ ] 第一代人形機器人：確認是不是以 InMoov 為基礎、會動到什麼程度，照片待上傳
- [ ] 第一個實驗候選：YOLO 船隻辨識 baseline
- [ ] 雙模式外骨骼計畫：五階段做到全身，復健外骨骼加獨立人形 AI 助理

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
