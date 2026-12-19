# 最強 AI 配置細節做法

人形人工智慧：AI 代理人為核心，身體負責物理行動。通用、支援最多事情、克服萬難；人 + AI 合併優勢，AI 穿在身上。

## 架構總覽

```mermaid
flowchart LR
  A[雲端代理人腦<br/>理解/記憶/規劃/對話] --> B[本地邊緣腦<br/>Jetson AGX Thor]
  B --> C[XREAL One Pro<br/>顯示 + 專用攝影頭]
  B --> D[SO-ARM101<br/>遙操作/模仿學習]
  B --> E[外骨骼<br/>穿戴復健/脫下自走]
  F[桌機 RTX 3080<br/>訓練/本地模型] --> B
```

## 硬體配置

| 部位 | 配置 | 做法 |
|---|---|---|
| 雲端腦 | AI 代理人 | 長期記憶、規劃、研究、調度工具；複雜推理走雲端 |
| 本地腦 | NVIDIA Jetson AGX Thor Developer Kit | JetPack 系統驗證先行：版本/功耗模式/溫度/網路；再跑 Nemotron 本地推理、GR00T VLA 動作模型 |
| 眼睛/顯示 | XREAL One Pro + 專用攝影頭 | 攝影頭影像進 Thor 做視覺辨識；AR 畫面給穿戴者；麥克風語音指令回傳代理人 |
| 手 | SO-ARM101 leader+follower 遙操作對 | 先做模仿學習/VLA demo；後續升級靈巧手等級 |
| 身體 | Hypershell Pro X 起步 → 全身外骨骼 + 模組化頭盔 | 雙模式：穿上是復健外骨骼，脫下是自走 AI 助理人形；算力/感測/電池/致動器全塞進外骨骼與頭盔，重量、熱、空間一起算 |
| 訓練桌機 | Ryzen 9 5900X / 128GB RAM / RTX 3080 10GB | 模型訓練、本地推理、開發驗證 |

## 軟體配置

- 本地模型：Ollama + qwen2.5:14b 自訂 persona 模型，temperature 0.3、context 16384；離線、即時、隱私任務走本地
- 代理人框架：OpenClaw 連接桌機，工具執行、網頁搜尋、記憶檔案；高風險動作（刪除/付款/外送/系統變更）先確認，操作寫 log
- 混合路由：即時控制與隱私 → 本地；複雜推理、長文、最新資訊 → 免費公開資源與雲端；重要數字雙來源交叉查證
- 視覺：YOLO 物件偵測（見下），ONNX → TensorRT 邊緣部署，FP16 先行、INT8 需校準，量測端到端延遲

## 影像辨識重啟配置（2026-12-19）

- 模型：YOLO26n（Ultralytics 8.4.245，`pip install ultralytics==8.4.245`）
- 環境：Python 3.12 venv，PyTorch CUDA 版（cu124），RTX 3080 訓練
- 資料：歷年船隻標註資料全數盤點（VOC XML / YOLO TXT），去重後 85/15 切分 train/val，seed 42
- 訓練：imgsz 640、batch 16、epochs 100、patience 20
- 評估：mAP50、mAP50-95、Precision、Recall，結果回填本 repo 論文筆記
- 轉移：船舶監測視覺 → 人形機器人視覺（看人、看物、避障、抓取前定位）

## 實作步驟

1. Thor 到貨：JetPack 安裝（16GB+ USB），純系統驗證，不先跑模型
2. Nemotron 本地跑通，橋接程式連雲端代理人
3. XREAL 影像/麥克風進 Thor，指令與畫面回傳
4. SO-ARM101 遙操作收集示範，模仿學習 demo
5. 外骨骼整合：致動、電池、散熱、重量預算表先行
6. 臨床/復健場域驗證，安全停機與人工接管優先

## 安全原則

- 敏感個資不進公開 repo；照片去 EXIF、打碼後才公開
- 機器人動作有人工確認與急停；低信心辨識不動作
- 本地優先處理隱私資料；雲端只送必要內容
- 每步有完成標準與驗證紀錄，再進下一步

## 三軌演化（長期）

- 矽基 Lv.1–21：機械 → 雲端 AI → 量子感測/通訊/運算/材料
- 碳基 Bio-Lv.1–9：分子胞器 → 人類；量子生物（光合作用相干、酵素穿隧、鳥類導航）
- 現階段主線仍是外骨骼 + Thor + XREAL 腦機介面雛形

## YOLO26 船隻訓練實測（2026-12-20）

- 資料清洗後 3,579 組（train 3,043／val 536，7,321 框，6 類，ship_0 僅 1 框無法評估）
- **mAP50 0.9716、mAP50-95 0.8055、Precision 0.9338、Recall 0.9243、F1 0.9279**
- 每類 AP50：ship_1 0.987、ship_2 0.999、ship_3 0.964、ship_4 0.915（最弱，Recall 0.776、漏檢 13）、ship_5 0.993
- 模型 5.193 MiB、參數 2.536M、5.4 GFLOPs；val inference 1.03 ms／張（batch 16），batch 1 實測 52.89 FPS、延遲 18.91 ms／張
- 信心分數平均 0.804／中位數 0.870（120 張、261 偵測）
- 環境：RTX 3080、Python 3.12.10、PyTorch 2.6.0+cu124、Ultralytics 8.4.245；epochs 100、imgsz 640、batch 16、patience 20、seed 42、cache ram、amp
- 完整數值、資料來源、失敗案例、限制與重現步驟見 [notes/thesis/CONCISE.md](thesis/CONCISE.md)
- 下一步：ONNX → TensorRT FP16 邊緣部署量測、獨立場景測試集、補 ship_0／ship_4 與夜間雨霧資料、追蹤（ByteTrack）減少閃爍
