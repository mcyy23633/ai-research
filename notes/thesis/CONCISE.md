# 自動船舶監測系統

> 精簡版：YOLO 船舶自動監測 → 人形機器人視覺。作者／教授姓名已遮蔽。

論文連結：https://hdl.handle.net/11296/stzf7g

## 論文資訊

| 項目 | 內容 |
|---|---|
| 題名 | 自動船舶監測系統 |
| 英文題名 | Automatic Ship Monitoring System |
| 論文連結 | https://hdl.handle.net/11296/stzf7g |
| 學位 | 碩士論文 |
| 年份 | 2023 |
| 語言 | 中文 |
| 研究主題 | YOLO 即時物件偵測、AIS 船舶自動識別、QGIS 地圖對照、船舶監測與警示 |
| 關鍵詞 | YOLO；卷積神經網路 CNN；物件偵測；AIS；QGIS；mAP；邊緣運算；人形機器人視覺；萬能掃描；3D 建模；數位孿生 |
| 作者／教授 | 已遮蔽 |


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

## 現代建議（2026-12-28 每週查核）

> 查核結論：主線維持 **YOLO26n**（本研究已實測，見文末），不回退 YOLO11、也不等 YOLO27——官方文件稱 YOLO27 權重／程式／套件支援尚不可用，預計 2027 年初、無確定日期。本週實質變化在部署工具鏈：Ultralytics 8.4.261–8.4.263 改善 TensorRT 11 INT8 匯出與追蹤，值得在獨立環境驗證，但不覆蓋既有訓練基準。官方 COCO 數值只作型號／版本排序參考，不可與本研究船舶 mAP 混比。

| 面向 | 建議（2026-12-28） |
|---|---|
| 模型 | YOLO26n 為邊緣基準（NMS-free、移除 DFL、ProgLoss＋STAL 顧小目標）；延遲有餘裕再測 YOLO26s，同資料集比 mAP／FPS／模型大小。YOLO27 未釋出前不排入實作 |
| 版本 | 訓練基準鎖定 Ultralytics 8.4.245 保重現性；部署驗證候選升至 8.4.263（2026-12-27）：8.4.261 的 TensorRT 11 INT8 匯出官方稱快 4–27 倍且免 NVIDIA ModelOpt、新增 INT8 QAT；8.4.262 解除 JetPack 7 的 TensorRT 11 限制，官方在 Jetson AGX Thor 報告 YOLO26n INT8 COCO 分數 37.99→39.09；8.4.259–8.4.263 改善低 FPS／遮擋追蹤與追蹤管線速度。先獨立環境同資料集驗證再升級 |
| 任務 | 偵測＋追蹤減少閃爍與 ID 跳換；分割／pose／depth 為 YOLO26 同家族選配，依機器人需求加，不全開。8.4.253 新增原生 YOLO26-OCR，可選配試讀船名／編號，先驗證中文與遠距小字再採用 |
| 資料 | 半自動標註＋人工校正；以場景／時間切分防洩漏；補夜間、雨霧、逆光與遠處小船 |
| Jetson 邊緣 | NVIDIA 下載頁現行仍為 JetPack 7.2.2（CUDA 13.2.2、TensorRT 11.4.1）；TensorRT 11.5.1 文件已支援 JetPack 7.3（CUDA 13.5，Thor／Orin），但 11.5.0 不支援 JetPack、勿裝上 Jetson——等 JetPack 7.3 正式下載再整組升級。`.engine` 須在目標 GPU＋同 TensorRT 版本上建置，不可跨機搬用，換 JetPack／TensorRT 就重建；DeepStream 須先確認與該 JetPack／TensorRT 的配對 |
| 量化順序 | 先 FP16（`quantize=16`）；INT8 僅在延遲／功耗需要時做，須用至少約 500 張具代表性的部署場景影像校準，並以 INT8 引擎自身 F1 曲線重選信心門檻；掉點過大再試 8.4.261 的 QAT 微調，量化後重新驗證漏檢率（尤其最弱類別） |
| 手機／其他邊緣 | Android 走 LiteRT INT8（靜態圖＋校準）、Apple 走 CoreML（新系統可評估 Core AI，CoreML 匯出未來將棄用）、Intel 走 OpenVINO；先以目標裝置實測延遲與 mAP 再定版 |
| 安全 | 低信心不觸發動作、本地推論保護隱私、量化與追蹤參數變更後重新驗證漏檢與 ID 跳換 |

來源（2026-12-28 查核）：[Ultralytics 8.4.263](https://github.com/ultralytics/ultralytics/releases/tag/v8.4.263)｜[8.4.262 TensorRT 11 on JetPack 7](https://github.com/ultralytics/ultralytics/releases/tag/v8.4.262)｜[8.4.261 TensorRT 11 INT8／QAT](https://github.com/ultralytics/ultralytics/releases/tag/v8.4.261)｜[YOLO27 預覽（未釋出）](https://docs.ultralytics.com/models/yolo27)｜[TensorRT 11.5.1 Release Notes](https://docs.nvidia.com/deeplearning/tensorrt/latest/getting-started/release-notes-11/11.5.1.html)｜[NVIDIA JetPack 下載與版本](https://developer.nvidia.com/embedded/jetpack/downloads)｜[TensorRT 匯出文件](https://docs.ultralytics.com/integrations/tensorrt)

<p align="center"><img src="images/yolo-old-vs-26.svg" width="900" alt="舊 YOLOv3 v4 與 YOLO26 對照"></p>
<p align="center"><b>圖：舊版 vs YOLO26</b> — 錨框→無錨框、模型變小、邊緣可跑；YOLO26 最終數值見文末 2026-12-20 重啟訓練結果</p>


<p align="center"><img src="images/yolo-diff-table.svg" width="900" alt="論文版與YOLO26差異表"></p>
<p align="center"><b>圖：差異表</b> — 架構／程式碼／速度／mAP／部署對照（YOLO26 最終結果見文末）</p>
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

## YOLO26 重啟訓練結果（2026-12-20）

> 論文影像辨識研究重啟：最新 YOLO26n，船隻標註資料清洗後全數訓練。敏感個資均未公開。

### 總體數值（val 536 張、1,077 個實例）

| 指標 | 數值 |
|---|---|
| mAP50 | **0.9716（97.16%）** |
| mAP50-95 | **0.8055（80.55%）** |
| Precision | **0.9338** |
| Recall | **0.9243** |
| F1（各類平均） | 0.9279 |
| 模型 | YOLO26n，121 layers（fused） |
| 參數 | 2,536,316（2.536M；fused 2,390,950） |
| 模型大小 | best.pt 5,445,630 bytes（5.193 MiB） |
| 運算量 | 5.4 GFLOPs |
| val 速度（batch 16） | preprocess 0.151 ms、inference 1.028 ms、postprocess 0.459 ms／張 |
| 實測 FPS（batch 1、120 張） | **52.89 FPS**，延遲 **18.91 ms／張**（含 Python 呼叫開銷） |
| 信心分數（120 張、261 個偵測） | 平均 0.804、中位數 0.870、最低 0.251、最高 0.967 |
| 訓練時間 | 100 epochs，約 1.37 小時（第一輪）；同 seed 重跑結果一致 |

### 每類 AP／Precision／Recall／F1／漏檢誤檢

| 類別 | val 圖片 | 實例 | AP50 | AP50-95 | Precision | Recall | F1 | TP | FP（誤檢） | FN（漏檢） |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ship_0 | 0 | 0 | — | — | — | — | — | 0 | 0 | 0 |
| ship_1 | 231 | 513 | 0.9872 | 0.8635 | 0.9830 | 0.9532 | 0.9679 | 511 | 882 | 2 |
| ship_2 | 37 | 112 | 0.9992 | 0.8460 | 0.9736 | 0.9896 | 0.9815 | 112 | 163 | 0 |
| ship_3 | 35 | 60 | 0.9636 | 0.8274 | 0.8899 | 0.9500 | 0.9190 | 60 | 104 | 0 |
| ship_4 | 161 | 314 | 0.9148 | 0.6736 | 0.8970 | 0.7764 | 0.8324 | 301 | 617 | 13 |
| ship_5 | 72 | 78 | 0.9930 | 0.8171 | 0.9253 | 0.9522 | 0.9386 | 75 | 95 | 3 |

註：TP／FP／FN 來自混淆矩陣（低信心門檻下統計，FP 含大量背景誤檢），與上表最佳門檻附近的 Precision 不可直接互算；比較時須註明門檻。ship_0 全資料僅 1 個框、val 無實例，無法評估。

### 資料集來源與清洗

| 項目 | 內容 |
|---|---|
| 來源 | 本地歷年船隻標註資料盤點：影像 33,921、XML 303、TXT 13,247；影像-標註配對 5,985 組 |
| 清洗規則 | 只保留 class 0–5、座標正規化 0–1、每行 5 欄的標註 |
| 剔除 | 類別超出 0–5 共 1,676 組（混入 VOC 等其他類別）；座標非正規化（像素座標）730 組 |
| 清洗後 | **3,579 組、7,321 個框** |
| 類別框數 | ship_0: 1、ship_1: 3,657、ship_2: 705、ship_3: 538、ship_4: 1,857、ship_5: 563 |
| 切分 | train 3,043／val 536（85/15，seed 42） |
| 類別名 | 原始編號對照船型未驗證，公開版只用 ship_0–ship_5，不亂標船型名 |

### 環境

| 項目 | 版本／規格 |
|---|---|
| OS | Windows 11（10.0.26300） |
| CPU／RAM | Ryzen 9 5900X／128 GB |
| GPU | NVIDIA GeForce RTX 3080 10 GB（訓練時顯示 12,287 MiB） |
| Python | 3.12.10（venv） |
| PyTorch | 2.6.0+cu124，CUDA 12.4 |
| Ultralytics | 8.4.245（YOLO26） |

### 超參數

| 參數 | 值 |
|---|---|
| model | yolo26n.pt 預訓練微調 |
| epochs | 100 |
| imgsz | 640 |
| batch | 16 |
| patience | 20 |
| optimizer／lr | auto（Ultralytics 預設，初始 lr 約 0.001） |
| seed | 42 |
| cache | ram |
| workers | 0 |
| amp | True（混合精度） |
| device | CUDA:0 |

### 失敗案例與限制

- ship_4 最弱：AP50-95 0.674、Recall 0.776、漏檢 13 個，為主要改進目標；ship_1／ship_4 背景誤檢最多。
- ship_0 只有 1 個框，等同未訓練；類別嚴重不平衡（ship_1 佔約一半框數）。
- val 與 train 同源切分，可能有同場景相似影像，mAP 97% 可能高估跨場景泛化；需獨立場景／時間切分測試集驗證。
- 論文已知限制仍在：浪花誤判、遠處小船信心低、夜間雨霧逆光資料不足。
- 單張圖信心分數不等於 mAP；低信心偵測不可直接觸發機器人動作。
- 訓練曾被重開機中斷一次、資料污染（VOC 類別＋像素座標）剔除 2,406 組後才得到乾淨結果；資料清洗不可省略。

### 重現步驟

```bash
python -m venv venv
venv/Scripts/python -m pip install torch torchvision --index-url https://download.pytorch.org/whl/cu124
venv/Scripts/python -m pip install ultralytics==8.4.245
```

```python
from ultralytics import YOLO
model = YOLO("yolo26n.pt")
model.train(data="ship_clean.yaml", epochs=100, imgsz=640, batch=16,
            device=0, patience=20, cache="ram", workers=0, amp=True, seed=42)
metrics = model.val(data="ship_clean.yaml", device=0)
print(metrics.box.map50, metrics.box.map, metrics.box.mp, metrics.box.mr)
```

`ship_clean.yaml`：train/val 路徑＋`names: {0: ship_0, 1: ship_1, 2: ship_2, 3: ship_3, 4: ship_4, 5: ship_5}`。標註格式每行 `class x_center y_center width height`（正規化 0–1）。


## YOLO26 下一輪：影片偽標註擴充結果（2026-12-20，Experiment E）

> 70 支船舶影片抽幀保留 9,086 張，實驗 C 模型偽標註 5,844 張／10,786 框；合併去重後 train 8,831（清洗標註 3,023＋影片偽標註 5,808）／val 526。設定同上一輪（YOLO26n、epochs 上限 100、imgsz 640、batch 16、patience 20、cache ram、amp、workers 0、seed 42），epoch 90 提前停止、best epoch 70、約 3.348 小時。敏感個資均未公開；類別名維持 ship_0–ship_5。

| 指標 | 上一輪（clean） | 這一輪（dataset_next） | 差異 |
|---|---:|---:|---:|
| 訓練資料 | 3,043 張 | 8,831 張 | 約 2.9 倍 |
| 驗證集 | 536 張 | 526 張 | 略不同，非完全同集 |
| mAP50 | 97.16% | **97.09%** | -0.07 pp，幾乎持平 |
| mAP50-95 | 80.55% | **81.11%** | +0.56 pp，框更準 |
| Precision | 93.38% | **93.85%** | +0.47 pp |
| Recall | 92.43% | **95.36%** | +2.93 pp，漏檢明顯減少 |
| F1 | 92.79% | **約 94.54%** | +1.75 pp |
| FPS（batch 1） | 52.89 | 未測 | 不可直接比較 |

每類 AP50：ship_1 0.986、ship_2 0.999、ship_3 0.963、ship_4 **0.926**（Recall **0.851**，上一輪 AP50 0.915／Recall 0.776，最弱類補起來了）、ship_5 0.980；ship_0 驗證集仍無樣本、無法評估。mAP50 持平主因是已貼近 97% 天花板、偽標註帶噪聲、驗證集略不同；主要收穫在 Recall 與 ship_4，對監測少漏船更有價值。

## YOLOv4 實測（2026-12-20）
COCO 預訓練零樣本、val 536 張/1,077 框合併 boat、OpenCV4 CPU 416：AP50 **88.20%**、P 0.7596、R 0.9155、F1 0.8303、TP986/FP312/FN91、3.14 FPS、權重 245.8 MiB。未船舶微調，與 YOLO26n 微調 97.16%/5.193MiB/52.89FPS 條件不同。建議部署用 YOLO26n，v4 作對照教學；舊 Darknet CUDA 在 3080 全零，用 OpenCV4 重現。

## 延伸：萬能掃描 → 3D 建模與數位孿生

船舶資料到頂後轉通用版：影像辨識 APP 擴成「萬能掃描」，所有事物都辨識，
掃描對象建立 3D 模型並同步數位孿生，給人看（QGIS＋資訊面板）也給機器人用。
綁定規格：[../vision-platform/docs/UNIVERSAL-SCAN-3D-TWIN.md](../vision-platform/docs/UNIVERSAL-SCAN-3D-TWIN.md)


## 互動體驗：影像辨識 APP

<p align="center"><img src="images/app-concept.svg" width="900" alt="影像辨識 APP 概念示意"></p>
<p align="center"><i>APP 目標介面概念圖（生成示意，非實測截圖；船名、識別碼與座標已遮蔽）。</i></p>

直接體驗研究：**[開啟影像辨識 APP](https://muse.ai/s/ying-xiang-bian-shi-app-xdxs7alxevxtqxoxz/UIRwKhNxt2lHzsvPeSQOyo1KGzt1q6-vX6j6br0FPwI)** — 允許攝影機與定位，對準人、物件或船隻即時辨識（也可上傳照片）；右上角船隻資訊面板＋QGIS 小窗顯示手機定位與估算船位（估算，非 AIS 即時船位），可匯出 GeoJSON、截圖做 AIS 人工對照。APP 體驗模型與論文 YOLO26n 微調模型不同，信心值不等於 mAP。
