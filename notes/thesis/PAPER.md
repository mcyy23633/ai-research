# 自動船舶監測系統

## 中文版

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


> 作者／教授姓名已遮蔽。本文包含學名（scientific / technical nomenclature）、數學公式與論文結構；英文版見 [PAPER-EN.md](PAPER-EN.md)，精簡版見 [CONCISE.md](CONCISE.md)。

### 摘要（Abstract）
本研究以即時物件偵測（real-time object detection）之 YOLO（You Only Look Once）卷積神經網路（Convolutional Neural Network, CNN）為核心，結合船舶自動識別系統（Automatic Identification System, AIS），建構自動船舶監測系統。原始實驗以 YOLOv3 於 10 類船舶達 mAP@IoU=0.50 為 90.66%，6 類細分船型為 49.43%。2026 年以 YOLO26n 重新訓練（清洗後 3,579 組、7,321 框），達 mAP50 97.16%、mAP50-95 80.55%、Precision 93.38%、Recall 92.43%、52.89 FPS。下一輪加入影片抽幀偽標註（pseudo-labelling）擴充至 train 8,831／val 526，mAP50 97.09% 近持平，Recall 提升至 95.36%，最弱類 ship_4 的 Recall 由 77.64% 提升至 85.1%。

**關鍵詞（Keywords）**：YOLO；卷積神經網路 CNN；物件偵測；AIS；mAP；邊緣運算（edge computing）；人形機器人視覺（humanoid robot vision）；萬能掃描（universal scan）；3D 建模（3D modeling）；數位孿生（digital twin）

### 1. 緒論（Introduction）
船舶監測傳統依賴人工瞭望，易漏看遠處小船與夜間目標。本研究以攝影機影像自動偵測船舶位置與類別，並以 AIS 資料對照船隻身分，產出監測與警示；同管線可轉移至人形機器人視覺，辨識人、物體與障礙。

### 2. 學名與術語（Nomenclature）
| 學名／英文 | 中文 | 說明 |
|---|---|---|
| You Only Look Once (YOLO) | 即時物件偵測模型 | 一次前向傳播同時預測邊界框與類別 |
| Convolutional Neural Network (CNN) | 卷積神經網路 | 卷積、池化、全連接組成之深度學習架構 |
| Automatic Identification System (AIS) | 船舶自動識別系統 | 船舶廣播身分、位置、航向之系統 |
| Intersection over Union (IoU) | 交併比 | 預測框與真值框重疊程度 |
| mean Average Precision (mAP) | 平均精度均值 | 各類別 AP 之平均 |
| Non-Maximum Suppression (NMS) | 非極大值抑制 | 去除重複偵測框 |
| Anchor box / Anchor-free | 錨框／無錨框 | 舊版預設框 vs 新版直接預測 |
| ByteTrack | 多目標追蹤 | 偵測後跨幀關聯，減少閃爍 |
| TensorRT / ONNX | 邊緣推論加速／模型交換格式 | 部署至 Jetson 等邊緣裝置 |
| Precision / Recall / F1-score | 精確率／召回率／F1 分數 | 分類評估指標 |

### 3. 方法（Methodology）
流程：影像收集 → 標註（annotation）→ 資料清洗 → 訓練（training）→ 驗證（validation）→ 推論（inference）→ AIS 對照 → 警示。

#### 3.1 數學公式（Mathematical Formulation）
邊界框以中心座標與寬高表示：$b=(x,y,w,h)$，信心分數（confidence）：
$$C = P(\text{object}) \times \text{IoU}_{\text{pred}}^{\text{truth}}$$

交併比（Intersection over Union, IoU）：
$$\text{IoU}=\frac{|B_p \cap B_g|}{|B_p \cup B_g|}$$

精確率、召回率與 F1 分數：
$$\text{Precision}=\frac{TP}{TP+FP},\quad \text{Recall}=\frac{TP}{TP+FN},\quad F_1=\frac{2\cdot\text{Precision}\cdot\text{Recall}}{\text{Precision}+\text{Recall}}$$

平均精度（Average Precision, AP）為 Precision–Recall 曲線下面積：
$$AP=\int_0^1 P(R)\,dR,\quad mAP=\frac{1}{N}\sum_{i=1}^{N} AP_i$$

邊界框回歸損失（Complete IoU, CIoU，現代 YOLO 常用）：
$$\mathcal{L}_{CIoU}=1-\text{IoU}+\frac{\rho^2(b,b^{gt})}{c^2}+\alpha v$$

推論速度與延遲：
$$FPS=\frac{\text{frames}}{\text{seconds}},\quad \text{Latency (ms)}=\frac{1000}{FPS}$$

#### 3.2 訓練配置（Training Configuration）
YOLO26n、Ultralytics 8.4.245、PyTorch 2.6.0+cu124、Python 3.12.10、NVIDIA GeForce RTX 3080；epochs=100、imgsz=640、batch=16、patience=20、cache=ram、amp（automatic mixed precision）啟用；train 3,043 / val 536，seed=42。

### 4. 實驗結果（Experimental Results）
| 實驗 | 模型 | 類別 | mAP50 | Precision | Recall |
|---|---|---|---|---|---|
| A（論文原始） | YOLOv3 | 10 | 90.66% | 0.91 | 0.84 |
| B（論文原始） | YOLOv3/v4 期 | 6 | 49.43% | 0.48 | 0.81 |
| C（2026 重訓） | YOLO26n | 6 (ship_0–ship_5) | **97.16%** | **0.9338** | **0.9243** |
| E（2026 影片偽標註擴充） | YOLO26n | 6 (ship_0–ship_5) | **97.09%** | **0.9385** | **0.9536** |

實驗 C 細節：mAP50-95 80.55%、F1 0.9279、模型 5.193 MiB、參數 2,536,316、5.4 GFLOPs、batch-1 實測 52.89 FPS（延遲 18.91 ms/張）。ship_0 全資料僅 1 框、驗證集無實例，無法評估；ship_4 最弱（AP50 0.915）。

### 4.1 YOLOv4 實測對照（2026-12-20，Experiment D）
以本機保存之 YOLOv4 COCO 預訓練權重（Darknet，257,717,640 bytes，約 245.8 MiB）於同一驗證集（536 張、1,077 框，6 類合併為單一 boat 類）零樣本（zero-shot）推論，OpenCV 4.10 DNN CPU、輸入 416×416、conf=0.25、IoU=0.50：AP50 **88.20%**、Precision **0.7596**、Recall **0.9155**、F1 **0.8303**、TP=986、FP=312、FN=91、平均信心 0.621、3.14 FPS（延遲 319 ms/張，CPU）。注意：此為 COCO 預訓練未以船舶資料微調（fine-tuning），與實驗 C 之 YOLO26n 船舶微調（97.16%、5.193 MiB、52.89 FPS GPU）條件不同，不可直接混比；其價值在證明舊架構零樣本已有可用召回，但誤檢（FP=312）與模型大小（約 47 倍）明顯落後。

**建議**：(1) 部署選 YOLO26n 邊緣版，YOLOv4 僅作歷史對照與教學；(2) 若必須用 v4，先以船舶資料微調並降 conf 門檻校準 Precision/Recall，再以 TensorRT FP16 加速；(3) 舊 Darknet CUDA 執行檔在 RTX 3080 上輸出全零（疑似架構不相容），重現請用 OpenCV 4.x DNN 或重編 Darknet；OpenCV 5 已移除 readNetFromDarknet。

### 4.2 下一輪：影片偽標註擴充（2026-12-20，Experiment E）

流程：70 支船舶影片抽幀保留 9,086 張，以實驗 C 模型偽標註（pseudo-labelling）5,844 張、10,786 框；與清洗標註合併去重後 dataset_next 為 train 8,831（清洗標註 3,023＋影片偽標註 5,808）／val 526。訓練設定與實驗 C 相同以利對照（YOLO26n、epochs 上限 100、imgsz=640、batch=16、patience=20、cache=ram、amp、workers=0、seed=42；Ultralytics 8.4.245、PyTorch 2.6.0+cu124、Python 3.12.10、RTX 3080）。訓練於 epoch 90 提前停止（early stopping），best epoch 為 70，耗時約 3.348 小時。

| 指標 | 實驗 C（clean） | 實驗 E（dataset_next） | 差異 |
|---|---:|---:|---:|
| 訓練資料 | 3,043 張 | 8,831 張 | 約 2.9 倍 |
| 驗證集 | 536 張 | 526 張 | 略不同，非完全同集 |
| mAP50 | 97.16% | **97.09%** | -0.07 pp，幾乎持平 |
| mAP50-95 | 80.55% | **81.11%** | +0.56 pp，框更準 |
| Precision | 93.38% | **93.85%** | +0.47 pp，誤報略少 |
| Recall | 92.43% | **95.36%** | +2.93 pp，漏檢明顯減少 |
| F1 | 92.79% | **約 94.54%** | +1.75 pp |
| FPS（batch 1） | 52.89 | 未測 | 不可直接比較 |

每類 AP50：ship_1 0.986、ship_2 0.999、ship_3 0.963、ship_4 **0.926**（Recall **0.851**，優於實驗 C 的 AP50 0.915／Recall 0.776）、ship_5 0.980；ship_0 驗證集仍無樣本，無法評估，屬資料本身缺失而非模型問題。解讀：mAP50 已貼近 97% 天花板且偽標註帶噪聲、驗證集張數略不同，持平不代表退步；主要收穫是 Recall 與最弱類 ship_4 補強，對監測用途（少漏船）價值高於 mAP50 再增 0.1 pp。類別名維持 ship_0–ship_5，原始編號對照船型未驗證，不亂標船型名。

### 5. 討論與限制（Discussion and Limitations）
浪花可能誤判為船舶；遠處小船信心分數較低；類別不平衡（class imbalance）使稀有船型不可靠；單張圖信心分數不等於整體 mAP。實驗 E 已合併影片偽標註再訓；驗證集與實驗 C 略不同（526 vs 536 張），且偽標註含模型自身偏差，跨場景／時間切分的獨立測試集仍待建立，以防資料洩漏（data leakage）與高估泛化。

### 6. 結論（Conclusion）
現代 YOLO26n 在準確率、速度與模型大小全面優於論文原始版本。船舶監測管線可轉移至人形機器人視覺（humanoid robot vision）；萬能掃描（universal scan）；3D 建模（3D modeling）；數位孿生（digital twin）與醫院場域之人、物、障礙辨識，配合邊緣運算（ONNX → TensorRT, FP16）即時部署。

### 7. 延伸：萬能掃描、3D 建模與數位孿生（Universal Scan, 3D Modeling and Digital Twin）
船舶偵測之後不會有更多資料，主線轉移到比較通用的版本：以影像辨識 APP 為基礎的「萬能掃描」，對象擴到所有事物（人、物、船隻、設備、障礙與環境），偵測＋分割＋深度＋多視角重建，把掃描對象建立 3D 模型（點雲 PLY、網格 OBJ、場景 glTF），同步成數位孿生（digital twin），同時給人看（QGIS 地圖與資訊面板，手機定位為觀測點）與給機器人用（結構化 JSON、障礙與抓取輸入）。此延伸與本論文的綁定關係、管線、雙模式、驗證指標（分割 IoU、深度誤差、Chamfer distance、姿態誤差、孿生同步延遲）與誠實邊界，見 [../vision-platform/docs/UNIVERSAL-SCAN-3D-TWIN.md](../vision-platform/docs/UNIVERSAL-SCAN-3D-TWIN.md)。單張影像生成的 3D 只是估計，精確建模需多視角或深度感測；低信心不觸發機器人實體動作。

### 8. 互動體驗：影像辨識 APP（Interactive Demo）

<p align="center"><img src="images/app-concept.svg" width="900" alt="影像辨識 APP 概念示意：攝影機辨識船隻、右上角船隻資訊、QGIS 地圖"></p>
<p align="center"><i>圖：影像辨識 APP 目標介面概念圖（生成示意，非實測截圖；船名、識別碼與座標已遮蔽，圖中數值僅為版面示意）。</i></p>

看論文的人可以直接用 APP 體驗本研究：**[開啟影像辨識 APP](https://muse.ai/s/ying-xiang-bian-shi-app-xdxs7alxevxtqxoxz/UIRwKhNxt2lHzsvPeSQOyo1KGzt1q6-vX6j6br0FPwI)**

使用方式：(1) 用手機或電腦瀏覽器開啟連結；(2) 允許攝影機與定位權限（定位供 QGIS 小窗顯示你的目前位置）；(3) 將鏡頭對準人、日常物件或船隻，即時畫框標示類別與信心值，可篩選類別、調整信心門檻；沒有攝影機時也可上傳照片辨識。偵測到船隻時，右上角顯示船隻分析與資訊面板，QGIS 地圖小窗顯示手機定位與估算船位，並可匯出 GeoJSON 供 QGIS 使用、以下載截圖做 AIS 人工對照。

誠實邊界：APP 內船位由觀測點（手機定位）＋方位＋距離推算，明確標示為**估算位置，非 AIS 即時船位**；商業 AIS 地圖不做未授權爬蟲，僅供人工截圖對照。此 APP 為論文管線（偵測 → 追蹤 → 決策 → QGIS 對照）的互動展示，體驗用模型與論文實驗 C 之 YOLO26n 船舶微調模型不同，APP 信心值不等於論文 mAP。

### 參考文獻（References，節選）
- Redmon, J. et al. You Only Look Once: Unified, Real-Time Object Detection. CVPR 2016.
- Bochkovskiy, A. et al. YOLOv4: Optimal Speed and Accuracy of Object Detection. arXiv:2004.10934, 2020.
- Ultralytics YOLO documentation, 2026.
