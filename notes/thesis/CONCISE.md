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

## 結果（論文原始數值）

> 論文內有兩組不同類別數的實驗，數值不可直接混比；下表分開列。單張圖的信心分數（如 25%）不等於整體 mAP。監測照片右上 AIS 地圖與時間戳已打碼。

### 實驗 A：YOLOv3，10 類船舶（論文表 7／表 8 與評估截圖）

| 指標 | 數值 |
|---|---|
| mAP@IoU=0.50 | **90.66%** |
| Precision／Recall／F1（conf=0.25） | 0.91／0.84／0.87 |
| 平均 IoU | 71.76% |
| 偵測總數／真值 | 1875／718 |
| TP／FP／FN | 605／62／113 |

| 類別 | AP | 類別 | AP |
|---|---|---|---|
| sailboat | 83.37% | tug | 89.18% |
| container | 96.42% | rv | 90.17% |
| pilot | 97.58% | naval | 91.67% |
| cruise | 97.34% | yacht | 80.91% |
| fishing | 79.92% | frigate | 100.00% |

註：論文表 7 的 FN 印為 13，與真值 718＝TP+FN 及評估截圖的 FN=113 不一致，此處採 113。表 8 fishing 列的 TP／FP 與評估截圖不同，故上表只列 AP。

### 實驗 B：6 類船舶（研究筆記終端機輸出）

| 指標 | 數值 |
|---|---|
| mAP@IoU=0.50 | **49.43%** |
| Precision／Recall／F1（conf=0.25） | 0.48／0.81／0.61 |
| 平均 IoU | 40.78% |
| 偵測總數／真值 | 3339／1249 |
| TP／FP／FN | 1012／1081／237 |

| 類別 | AP | 類別 | AP |
|---|---|---|---|
| ore carrier（礦砂船） | 53.47% | general cargo ship（雜貨船） | 49.56% |
| container ship（貨櫃船） | 52.18% | fishing boat（漁船） | 45.87% |
| bulk cargo carrier（散裝船） | 53.63% | passenger ship（客船） | 41.86% |

註：另一筆記曾記 mAP 49.48%，與詳細終端機輸出的 49.43% 略有出入，此處採詳細輸出。論文正文「船舶辨識率 49.43%」指此組，結論「90% 以上」指實驗 A，兩者類別與測試條件不同。

### 指標公式（修正版）

- Precision = TP / (TP + FP)
- Recall = TP / (TP + FN)
- F1 = 2·Precision·Recall / (Precision + Recall)
- IoU = 交集面積 / 聯集面積
- AP = Precision–Recall 曲線下面積；mAP = 各類別 AP 的平均

### 限制

- 浪花可能被誤判為船舶；遠處小船信心分數較低。
- 部分船型樣本少，類別 AP 落差大。
- 只辨識「是不是船」較準；細分船型更難。
- AIS 對照可補足船隻身分，但自動交互分析仍待完成。

## 現代建議（2026 更新）

| 面向 | 建議 |
|---|---|
| 模型 | 新一代 YOLO（YOLO11 以後）小／中型號，比 mAP、FPS、大小 |
| 任務 | 偵測＋追蹤減少閃爍；分割／pose 選配 |
| 資料 | 半自動標註＋人工校正；切分防洩漏；補夜間雨霧逆光 |
| 邊緣部署 | ONNX → TensorRT／OpenVINO／CoreML；FP16 優先 |
| 安全 | 低信心不動作、本地推論保護隱私 |

<p align="center"><img src="images/yolo-old-vs-26.svg" width="900" alt="舊 YOLOv3 v4 與 YOLO26 對照"></p>
<p align="center"><b>圖：舊版 vs YOLO26</b> — 錨框→無錨框、模型變小、邊緣可跑；YOLO26 為 epoch 9 訓練中數值，最終以 results.json 為準</p>


<p align="center"><img src="images/yolo-diff-table.svg" width="900" alt="論文版與YOLO26差異表"></p>
<p align="center"><b>圖：差異表</b> — 架構／程式碼／速度／mAP／部署對照（YOLO26 epoch9訓練中）</p>
<p align="center"><img src="images/yolo-code-diff-table.svg" width="900" alt="程式碼差異表"></p>
<p align="center"><b>圖：程式碼差異表</b> — Darknet cfg vs Python model.train()</p>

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
