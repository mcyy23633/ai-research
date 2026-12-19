# 論文精簡版

> YOLO 船舶自動監測 → 人形機器人視覺。作者／[已遮蔽]姓名已遮蔽。

## 圖片

![YOLO 船舶偵測示意](images/detection-example.svg)

![訓練流程](images/training-loop.svg)

![邊緣部署](images/edge-deployment.svg)

## 一張圖看懂

```mermaid
flowchart LR
  A[攝影機影像] --> B[YOLO 偵測]
  B --> C[船舶框選＋類別]
  C --> D[AIS 資料對照]
  D --> E[監測／警示]
  B -.轉移.-> F[機器人視覺]
```

## 重點表

| 項目 | 內容 |
|---|---|
| 問題 | 船舶監測靠人工、易漏看 |
| 方法 | YOLO 即時物件偵測 |
| 資料 | 影像標註＋AIS 船舶資訊 |
| 流程 | 收集→標註→訓練→推論→對照 |
| 產出 | 船舶位置、類別、警示 |
| 轉移 | 同管線換目標＝機器人看人／物／障礙 |

## 流程

```mermaid
flowchart TD
  A[收集影像] --> B[標註船舶] --> C[訓練 YOLO] --> D[即時推論] --> E[評估修正] --> C
```

## 現代建議（2026 更新）

| 面向 | 建議 |
|---|---|
| 模型 | 新專案優先評估新一代 YOLO（YOLO11 以後）小／中型號，先比 mAP、FPS、模型大小再定版 |
| 任務 | 偵測＋追蹤（ByteTrack 類）減少閃爍；需要輪廓時加分割，需要姿態時加 pose |
| 資料 | 標註工具半自動預標＋人工校正；切分 train/val/test 避免同場景洩漏；補夜間、雨霧、逆光 |
| 訓練 | 預訓練權重微調、混合精度、早停；記錄資料版本與參數，可重現 |
| 邊緣部署 | 匯出 ONNX → TensorRT（Jetson）／OpenVINO（Intel）／CoreML；FP16 優先，INT8 需校準驗精度 |
| 即時性 | 固定輸入尺寸、批次=1、量測端到端延遲（擷取→推論→後處理），不只看模型 FPS |
| 機器人 | 偵測結果接深度／雙目估距，再進規劃；本地推論保護隱私，雲端只做訓練與更新 |
| 安全 | 低信心不動作、追蹤遺失降速、硬體急停獨立於視覺模型 |

```mermaid
flowchart LR
  A[攝影機] --> B[邊緣推論 ONNX/TensorRT] --> C[追蹤＋深度估距] --> D[規劃／警示]
  D -.困難樣本.-> E[離線標註再訓練] --> B
```

## 檔案導覽

| 想看 | 檔案 |
|---|---|
| 模型 | [yolo-models.md](yolo-models.md) |
| 資料 | [ais-data.md](ais-data.md) |
| 範例 | [examples/](examples/) |
| 完整版 | [README.md](README.md) |

## 轉機器人視覺檢查

- [ ] 換標註類別（人／手／障礙）
- [ ] 邊緣運算即時推論
- [ ] 雙目深度＋距離估計
- [ ] 隱私：本地處理、不上傳人臉

## 圖解

![YOLO 船舶監測流程](images/pipeline.svg)

![轉移人形機器人視覺](images/robot-vision.svg)
