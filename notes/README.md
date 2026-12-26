# notes — 筆記總目錄

研究筆記放在這裡。建議照底層到上層的順序讀：先懂電路和邏輯，
再看 AI 的歷史，這樣後面的模型和演算法會比較好理解。

## 閱讀順序

| 順序 | 筆記 | 內容 | 狀態 |
| --- | --- | --- | --- |
| 1 | [circuit-digital-logic.md](circuit-digital-logic.md) | 電路結構與數位邏輯結構 | 已完成 |
| 2 | [ai-history.md](ai-history.md) | AI 的進化史 | 已完成 |
| 3 | [humanoid-gen1.md](humanoid-gen1.md) | 第一代人形人工智能半成品 | 半成品，照片和進度已記錄，細節待確認 |
| 4 | [learning-roadmap.md](learning-roadmap.md) | 學習路線圖 | 草稿 |
| 5 | [ai-smart-glasses.md](https://github.com/mcyy23633/ai-smart-glasses/blob/main/notes/ai-smart-glasses.md) | AI 智慧型眼鏡 | 已搬到獨立儲存庫 [ai-smart-glasses](https://github.com/mcyy23633/ai-smart-glasses) |
| 6 | [computer-vision/README.md](computer-vision/README.md) | 電腦視覺（2019–2020 早期筆記整理） | 3 篇：MATLAB 追蹤、分割、樹莓派 TensorFlow |
| 7 | [raspberry-pi/README.md](raspberry-pi/README.md) | 樹莓派筆記（2017–2024） | 94 則：Docker、GPIO、Linux 指令、套件清單 |
| 8 | [thesis/README.md](thesis/README.md) | 碩士論文筆記（2016–2024） | 91 則：YOLO 模型、AIS 資料、TensorFlow、論文寫作 |
| 9 | [exoskeleton-dual-mode.md](exoskeleton-dual-mode.md) | 雙模式外骨骼計畫：穿戴式復健外骨骼／獨立人形 AI 助理 | 計畫階段 |
| 10 | [vla-wam-so-arm101-thor.md](vla-wam-so-arm101-thor.md) | 從 VLA 到 WAM：SO-ARM101、Jetson AGX Thor 與人形 AI 的模型路線 | 研究筆記（2026-12-22） |
| 11 | [thor-aika-integration-2026-12-26-evening.md](thor-aika-integration-2026-12-26-evening.md) | Thor 本地 AI 助理模式、DeepStream、Nemotron／Kokoro sidecar、GR00T／Cosmos、VRChat 探索與訓練計畫 | 研究紀錄（2026-12-26） |
| 12 | [thor-aika-evening-2026-12-26-night.md](thor-aika-evening-2026-12-26-night.md) | Thor 本地 AI 助理晚間整合：聲紋取消、3D 呈現修復、字幕與 HUD、桌面感知、Google／YouTube 放歌與換歌、互動影片 | 研究紀錄（2026-12-26） |

## 各篇筆記的內容

### 電路結構與數位邏輯結構 — circuit-digital-logic.md

- 馮紐曼架構：CPU、記憶體、輸入、輸出、系統匯流排
- 基本邏輯閘：AND、OR、NOT、XOR，附真值表和布林代數
- 半加器、全加器：用邏輯閘做出加法
- D 型正反器：時序邏輯，1 位元的記憶體
- 圖：全部都是用程式畫的 SVG，放在 `images/` 裡

### AI 的進化史 — ai-history.md

| 時期 | 主題 | 圖片 | 程式碼 | 數學 | 論文 |
| --- | --- | --- | --- | --- | --- |
| 1. 1950–1956 | 起點：圖靈測試、達特茅斯會議 | 有 | 規則對話 | 感知器公式 | 有 |
| 2. 1960–1980 | 熱潮與寒冬、專家系統 | 有 | if-then 規則 | 貝氏定理 | 有 |
| 3. 1986–2011 | 神經網路回來 | 有 | 感知器 | sigmoid、梯度下降 | 有 |
| 4. 2012–2016 | 深度學習爆發 | 有 | PyTorch CNN | ReLU、softmax、ResNet、GAN | 有 |
| 5. 2017–2022 | 語言模型時代 | 有 | 自注意力 | 注意力公式 | 有 |
| 6. 2023–現在 | 多模態、Agent、邊緣 AI | 有 | AI Agent | 餘弦相似度、量化 | 有 |

### 第一代人形人工智能 — humanoid-gen1.md

- 白色 3D 列印的上半身：頭加胸，戴牛仔帽，胸前有一塊平板螢幕
- 人臉偵測已經在跑，筆電畫面上有綠框標出人臉
- 照片已拍好待上傳；細節（是不是以 InMoov 為基礎、會動到什麼程度）待確認

### AI 智慧型眼鏡 — 已搬到獨立儲存庫

- 2024 年 3 月開發中的 AI 眼鏡，目標是取代手機
- 插 SIM 卡獨立上網、打電話，影像辨識每秒 2–3 張
- 想用 VR 手勢追蹤控制；螢幕的分光稜鏡還沒找到合適的
- 新位置：[mcyy23633/ai-smart-glasses](https://github.com/mcyy23633/ai-smart-glasses)

### 電腦視覺 — computer-vision/

- 2019–2020 年早期筆記整理的三篇：MATLAB 影像物體追蹤、顏色的圖像分割、樹莓派 TensorFlow 物件檢測
- 是現在 YOLO、人形機器人視覺的源頭

### 樹莓派 — raspberry-pi/

- 2017–2024 年 Google Keep 搬遷過來的 94 則：Docker 安裝、系統設定、Pi 規格、GPIO 與周邊、AI 語音助理、Linux 指令、軟體套件清單
- 樹莓派是人形機器人視覺與邊緣運算的起點

### 碩士論文 — thesis/

- 2016–2024 年 Google Keep 搬遷過來的 91 則：YOLO 模型架構與評估、AIS 船隻資料、TensorFlow 筆記、論文本文與架構、實驗設備、研究所歷程
- 論文題目：基於 YOLO 模型之自動船舶監測系統

### 學習路線圖 — learning-roadmap.md

下一階段可以往哪裡走的草稿，包括 YOLO 船隻辨識和 Thor 邊緣部署的方向，
還沒有定案，方向確認後再改。

### 雙模式外骨骼計畫 — exoskeleton-dual-mode.md

- 同一台機器兩種模式：穿上是復健外骨骼，脫下來是自己會走路、會工作的人形 AI 助理
- 起點是已擁有的 Hypershell Pro X（髖部助力），分五階段做到全身：下肢補齊、上半身、靈巧手、全身整合與意圖感測、獨立模式
- XREAL One Pro 是兩種模式的視覺介面，Jetson AGX Thor 是車載 AI 運算
- 復健外骨骼是二類醫療器材，要走臨床試驗和食藥署許可

## 圖片放在哪裡

圖片都在 `images/` 裡：

- `01-1950s.webp`、`02-1960-1980.webp`、`03-1986-2011.webp`、`04-2012-2016.webp`、`05-2017-2022.webp`、`06-2023-now.webp`：AI 進化史第 1–6 段的插圖
- `circuit-structure.svg`、`logic-gates.svg`、`half-adder.svg`、`full-adder.svg`、`d-flip-flop.svg`：電路圖
- `gen1-01-workshop.jpg`、`gen1-02-torso.jpg`、`gen1-03-head-electronics.jpg`：第一代人形機器人的照片，待上傳

## 新增一篇筆記的方法

1. 在 `notes/` 新增一個 `.md` 檔案，檔名用英文加底線。
2. 開頭先寫一句話說明這篇在講什麼，再列出本篇內容。
3. 寫完後回到這個檔案的表格加上一行，並在根目錄 `README.md` 的筆記一覽也加上一行。
