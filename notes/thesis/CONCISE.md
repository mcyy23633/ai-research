# 論文精簡版

> YOLO 船舶自動監測 → 人形機器人視覺。作者／教授姓名已遮蔽。

<p align="center"><img src="images/photo-detection.svg" width="900" alt="YOLO 船舶偵測示意"></p>
<p align="center"><b>圖 1：論文照片 — YOLO 船舶偵測</b> — 即時框選船舶＋信心分數（EXIF 已移除）</p>

## 一張圖看懂

攝影機影像 → YOLO 偵測 → 船舶框選＋類別 → AIS 資料對照 → 監測／警示；同管線轉移機器人視覺。

<p align="center"><img src="images/pipeline.svg" width="900" alt="YOLO 船舶監測流程"></p>
<p align="center"><b>圖 2：監測流程</b> — 收集→標註→訓練→推論→對照</p>
<p align="center"><img src="images/photo-monitoring.svg" width="900" alt="論文照片：海面船舶監測與 AIS 對照"></p>
<p align="center"><b>論文照片：海面監測</b> — 偵測框＋右上 AIS 地圖對照</p>
<p align="center"><img src="images/photo-monitoring-2.svg" width="900" alt="論文照片：海面監測截圖"></p>
<p align="center"><b>論文照片：監測截圖</b> — 海面偵測＋AIS 地圖</p>
<p align="center"><img src="images/photo-monitoring-3.svg" width="900" alt="論文照片：海面監測截圖"></p>
<p align="center"><b>論文照片：監測截圖</b> — 船舶框選＋地圖對照</p>
<p align="center"><img src="images/photo-qgis-map.svg" width="900" alt="論文照片：QGIS 地圖"></p>
<p align="center"><b>論文照片：QGIS 地圖</b> — 船舶位置地圖化</p>

## 重點

| 項目 | 內容 |
|---|---|
| 問題 | 船舶監測靠人工、易漏看 |
| 方法 | YOLO 即時物件偵測 |
| 資料 | 影像標註＋AIS 船舶資訊 |
| 產出 | 船舶位置、類別、警示 |
| 轉移 | 同管線換目標＝機器人看人／物／障礙 |

<p align="center"><img src="images/photo-dataset.svg" width="900" alt="論文照片：船舶影像資料集"></p>
<p align="center"><b>論文照片：影像資料集</b> — 標註訓練用的船舶影像</p>
<p align="center"><img src="images/photo-neural.svg" width="900" alt="論文圖：神經網路"></p>
<p align="center"><b>論文圖：神經網路</b> — 輸入→隱藏層→輸出</p>
<p align="center"><img src="images/photo-cnn.svg" width="900" alt="論文圖：CNN 架構"></p>
<p align="center"><b>論文圖：CNN 架構</b> — 卷積→池化→全連接</p>
<p align="center"><img src="images/training-loop.svg" width="900" alt="訓練流程"></p>
<p align="center"><b>圖 3：訓練流程</b> — 標註、訓練、評估、修正循環</p>
<p align="center"><img src="images/photo-training-chart.svg" width="900" alt="論文照片：訓練曲線"></p>
<p align="center"><b>論文照片：訓練曲線</b> — loss 下降過程</p>
<p align="center"><img src="images/photo-eval-results.svg" width="900" alt="論文照片：評估結果"></p>
<p align="center"><b>論文照片：評估結果</b> — 各類別 AP 與 mAP</p>

## 現代建議（2026 更新）

| 面向 | 建議 |
|---|---|
| 模型 | 新一代 YOLO（YOLO11 以後）小／中型號，比 mAP、FPS、大小 |
| 任務 | 偵測＋追蹤減少閃爍；分割／pose 選配 |
| 資料 | 半自動標註＋人工校正；切分防洩漏；補夜間雨霧逆光 |
| 邊緣部署 | ONNX → TensorRT／OpenVINO／CoreML；FP16 優先 |
| 安全 | 低信心不動作、本地推論保護隱私 |

<p align="center"><img src="images/edge-deployment.svg" width="900" alt="邊緣部署"></p>
<p align="center"><b>圖 4：邊緣部署</b> — 攝影機→邊緣推論→追蹤深度→規劃警示</p>

## 轉機器人視覺

- [ ] 換標註類別（人／手／障礙）
- [ ] 邊緣運算即時推論
- [ ] 雙目深度＋距離估計
- [ ] 隱私：本地處理、不上傳人臉

<p align="center"><img src="images/robot-vision.svg" width="900" alt="轉移人形機器人視覺"></p>
<p align="center"><b>圖 5：轉移人形機器人視覺</b> — 同管線換目標</p>

## 檔案導覽

| 想看 | 檔案 |
|---|---|
| 模型 | [yolo-models.md](yolo-models.md) |
| 資料 | [ais-data.md](ais-data.md) |
| 範例 | [examples/](examples/) |
| 完整版 | [README.md](README.md) |
