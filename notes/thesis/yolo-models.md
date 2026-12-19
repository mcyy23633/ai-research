# YOLO 模型筆記

碩士論文的 YOLO 模型架構、評估指標、資料增強腳本筆記。

## 摘要

本筆記收錄碩士論文研究中的 YOLO 模型相關內容：類神經網路架構（卷積層、池化層、Grid Cell、Anchor Box、FPN、Residual Network）、YOLOv3／YOLOv4 模型架構（YOLOv4 為 CSPDarknet53 骨幹、SPP＋PAN 頸部、YOLO HEAD）、評估指標（mAP、IoU）與資料增強腳本，並附 YOLO9000 論文連結與常用術語表。評估結果見「結果」一節。

## 關鍵字

YOLO、YOLOv3、YOLOv4、CSPDarknet53、mAP、IoU、資料增強、船舶偵測

## 背景

本筆記為碩士論文「基於YOLO模型之自動船舶監測系統」（[學校已遮蔽]海事資訊科技系，[指導已遮蔽][教授已遮蔽][[教授已遮蔽]姓名已遮蔽]；見 thesis-writing.md）的模型研究部分。研究以 YOLO 物件偵測模型辨識港邊攝影機拍攝的船舶影像，辨識結果再對照 AIS 資料確認船舶資訊（見 thesis-writing.md「實驗結果」一則）。

## 模型架構

### 類神經網路架構

- 原始標題：類神經網路架構
- 標籤：[學術]論文
- 日期：建立 2021年4月20日

```
類神經網路架構
1.卷積神經網路
1.1.卷積層
1.2.池化層
1.3Flatten
1.4全連接層
2.Grid Cell輸出
3.Anchor Box
4.Loss function
5.Feature Pyramid Network (FPN)
6.Residual Network
YOLOv3網路架構
```

### 類神經網路架構（長文版）

- 原始標題：類神經網路架構
- 標籤：[學術]論文
- 日期：建立 2021年5月7日
- 圖片：2 張（Netron 網路架構圖，層級方框與連線）

```
本論文藉由Netron模型視覺化工具查看cfg文件，而此文件是本論文訓練生產出的船舶網路模型，此模型的主要辨識方法如下：
CSPNet是在以讓圖片隨機變化各種組合的同時節省效能的方法，將圖片的特徵並且鏡射為兩張圖片，然後在不同層階將它們合併，經由這種方式創造出不同的辨識圖像，提高辨識精度和速度。
如圖(12)YOLO-SPP使用了局部特徵和分段特徵的融合，增加特徵讓圖像獲得更多的辨識多元性，而所需的效能非常低，並且增強檢測的能力。
```

### YOLO

- 原始標題：YOLO
- 標籤：[學術]論文
- 日期：建立 2021年5月7日
- 圖片：1 張（流程圖：開始 → 拍攝大量船舶照片 → 影像標註(Labeling) → 深度學習網路訓練 → 輸出辨識結果）

```
如(圖10)流程圖，假設YOLO的環境已經架設好了，將之前的圖片整理到作為訓練的位置資料夾，將每張有船舶的圖像進行標註(圖13)，用於YOLO學習辨別物件，製作好訓練集後(圖14)(圖15)，讓YOLO開始訓練，然後就獲得船舶辨識模型，即可測試船舶影像。
```

### 而 YOLOv4 模型的架構由三部分組成

- 原始標題：而 YOLOv4 模型的架構由三部分組成
- 標籤：LV.3 [YOLOv4]
- 日期：建立 2021年12月8日

```
BackBone: CSPDarknet53
Neck: SPP+PAN
HEAD: YOLO HEAD
```

### （無標題）res_block / YOLOv3 筆記

- 原始標題：（空白）
- 標籤：LV.3 [YOLOv4]
- 日期：建立 2021年4月30日
- 圖片：1 張（YOLOv3 輸出結構圖：輸入 416×416×3，經 CNN 卷積、32/16/8 倍下採樣、2 倍上採樣，輸出 13×13×3×(4+1+80)、26×26×3×(4+1+80)、52×52×3×(4+1+80)）

```
res1, res2, …, res8 等，表示 res_block 裏面含有多少個 res_unit。每個 res_unit 需要一個 add 層，一共有 1 + 2 + 8 + 8 + 4 = 23 res_unit，包含 23 add 層。每個 res_block 都會用一個零填充，一共有 5 個 res_block，5 個 Zero Padding。
每一層 Batch Normalization 後面都會接一層 LeakyReLU，Batch Normalization 層和 LeakyReLU 層數量完全一樣 (72 層)。
upsample 2 次，concatenate 2 次。
YOLOv3 沒有池化層和全連接層。前向傳播過程中，feature map 尺寸縮小是通過改變卷積核的步長來實現的。
```

### （無標題）Yolo_v3_Structure 架構圖記事

- 原始標題：（空白）
- 標籤：LV.3 [YOLOv4]
- 日期：建立 2021年4月30日
- 圖片：1 張（Yolo_v3_Structure 彩色架構圖：Darknet-53，含 DBL、res1、res2、res8、res8、res4、route_1、route_2、route_3、y1、y2、y3、feature_map）
- 內容：無內文，僅有上述 1 張圖片。

### （無標題）YOLOv3 加深網絡筆記

- 原始標題：（空白，內文首句為「YOLOv3 加深網絡，同時收窄網絡。」）
- 標籤：LV.3 [YOLOv4]
- 日期：建立 2021年4月30日
- 圖片：1 張（(a) ResNet / (b) Feature Pyramid Net 對照圖）

```
YOLOv3 加深網絡，同時收窄網絡。

In our experiments with COCO [10] we predict 3 boxes at each scale so the tensor is N × N × [3 * (4 + 1 + 80)] for the 4 bounding box offsets, 1 objectness prediction, and 80 class predictions.
對於 COCO 數據集，YOLOv3 預測輸出三個尺寸 13 × 13 × 3 × 85，26 × 26 × 3 × 85，52 × 52 × 3 × 85。因此在預測 52 × 52 輸出時，受益於之前所有的計算以及網絡前期的細粒度特性。

YOLOv2 有 5 個尺寸預選框，YOLOv3 有 3 個尺寸預選框，但是 YOLOv3 有 3 個檢測輸出層，所以 YOLOv3 預測的 bounding box 比 YOLOv2 要多。
YOLOv2: 13 × 13 × 5 = 845。
YOLOv3: (13 × 13 + 26 × 26 + 52 × 52) × 3 = (169 + 676 + 2704) × 3 = 3549 × 3 = 10647
```

### （無標題）k-means bounding box priors 筆記

- 原始標題：（空白）
- 標籤：LV.3 [YOLOv4]
- 日期：建立 2021年4月30日，編輯 2022年2月12日
- 圖片：2 張（Darknet-53 / YOLOv3 網路架構表；YOLOv3 network Architecture 彩色架構圖）

```
我們仍然使用 k-means clustering 來確定 bounding box priors。我們只是隨意選擇了 9 clusters and 3 scales，然後將這些 clusters 在各個尺度之間平均分配。在 COCO 數據集上，9 clusters 是：(10 × 13), (16 × 30), (33 × 23), (30 × 61), (62 × 45), (59 × 119), (116 × 90), (156 × 198), (373 × 326)。

network resolution = 416 × 416

82 detection - scale 1
13 × 13 = 169 feature map stride = 32 416 / 32 = 13
13 × 13 × 3 = 507 大尺度 box
stride = 32，下採樣數較高。feature map 的感受野較大，適合檢測圖像中尺寸較大的對象。COCO dataset bounding box priors (116 × 90), (156 × 198), (373 × 326)。

94 detection - scale 2
26 × 26 = 676 feature map stride = 16 13 × 2 = 26
26 × 26 × 3 = 2028 中尺度 box
stride = 16，下採樣數中等。feature map 的感受野中等，適合檢測圖像中尺寸中等的對象。COCO dataset bounding box priors (30 × 61), (62 × 45), (59 × 119)。

106 detection - scale 3
52 × 52 = 2704 feature map stride = 8 26 × 2 = 52
52 × 52 × 3 = 8112 小尺度 box
stride = 8，下採樣數較低。feature map 的感受野較小，適合檢測圖像中尺寸較小的對象。COCO dataset bounding box priors (10 × 13), (16 × 30), (33 × 23)。
```

### 關於YOLO網路

- 原始標題：關於YOLO網路
- 標籤：[學術]論文、LV.3 [YOLOv4]
- 日期：建立 2021年4月18日，編輯 2021年4月20日
- 圖片：6 張（YOLO 邊界框公式圖：b_x = σ(t_x)+c_x 等，Pr(object)×IOU；網格格子示意圖；Precision／Recall／IoU 示意圖 3 張；MS COCO Object Detection 折線圖）

```
記事
```

### （無標題，圖片筆記）

- 原始標題：（空白）
- 標籤：[學術]論文、LV.3 [YOLOv4]
- 日期：建立 2021年4月19日
- 圖片：1 張（LabelImg 標註工具截圖：漁船照片上有藍色標註框，右側檔案清單顯示 Ship_39101.jpg 等檔名，Box Labels 為 Fishing vessel、BK7446、Port of Kaohsiung）

```
記事
```

## YOLOv4 的貢獻與技巧

### YOLOv4

- 原始標題：YOLOv4
- 標籤：LV.3 [YOLOv4]
- 日期：建立 2021年4月20日，編輯 2021年4月27日
- 圖片：1 張（訓練過程截圖拼圖：訓練損失曲線、終端機畫面、數據表格、GPU 監控畫面）

```
YOLOv4 主要带来了 3 点新贡献：提出了一种高效而强大的目标检测模型。使用 1080Ti 或 2080Ti 就能训练出超快、准确的目标检测器。在检测器训练过程中，验证了最先进的 Bag-of-Freebies 和 Bag-of-Specials 方法对目标检测器的影响。改进了 SOTA 方法，使其更有效、更适合单 GPU 训练。
```

### 該研究的主要貢獻如下：

- 原始標題：該研究的主要貢獻如下：
- 標籤：LV.3 [YOLOv4]
- 日期：建立 2021年12月8日

```
建立了一個高效強大的目標檢測模型，並且使用 1080Ti 或 2080Ti 的 GPU 就可以進行訓練

驗證了SOTA (State of the Art) 的 Bag-of-Freebies 和 Bag-of-Specials 目標檢測方法在檢測器訓練過程中的影響

改進了一些 tricks、SOTA 的方法，包括 CBN、PAN、SAM 等，使之更加高效，並能夠在單 GPU 上訓練

在Browse State-of-the-Art網站裡按領域、任務和數據集採集了最先進水平 (SOTA) 的論文，SOTA (State of the Art) 就是指目前技術的最優算法，並以此為衡量標準
```

### 什麼是Bag-of-Freebies、Bag-of-Specials、tricks?

- 原始標題：什麼是Bag-of-Freebies、Bag-of-Specials、tricks?
- 標籤：LV.3 [YOLOv4]
- 日期：建立 2021年12月8日
- 圖片：1 張（Two-Stage Detector / One-Stage Detector 對照架構圖）

```
我們將介紹 Bag-of-Freebies (BoF) 和 Bag-of-Specials (BoS)，並針對目標檢測的訓練策略和架構的選擇。
Bag-of-Freebies 是一組訓練方法，它們只會增加訓練成本或改變訓練策略，但不會增加推理成本。Bag-of-Freebies 的方法有數據增強、數據分佈不均衡的處理、目標函數設計等。
Bag-of-Specials 是一組增加推理成本的插件模塊和後處理方法，但可以在換取巨大精度的提高。Bag-of-Specials 的方法有增大感受野、特徵集成、後處理等。
Bag-of-Freebies：
● Data Augmentation：數據增強的目的是增加輸入圖像的可變性，從而使設計的目標檢測模型對從不同環境中獲取的圖像具有更高的魯棒性。例如，光度失真和幾何失真是最常用的數據增強方式。
  ◦ Photometric distortions：亮度、對比度、色調、飽和度和噪聲。
  ◦ Geometric distortions：隨機縮放、裁剪、翻轉、旋轉。
● 數據不平衡：目標檢測中數據不平衡的問題是不同類別數據之間的數據不平衡。在數據集中最常出現的兩個問題是：（1）不同類別之間數據分佈不平衡；（2）小物體與大物體數據分佈不平衡。
● 目標函數設計：設計更有效的目標函數，如設計更合理的損失函數。
Bag-of-Specials：
● 增大感受野：SPP、ASPP、RFB。
● 注意力機制：Squeeze-and-Excitation (SE)、Spatial Attention Module (SAM)。
● 特徵集成：跳躍連接（skip connections）、超列（hypercolumns）、加權特徵融合（BiFPN）。
● 激活函數：ReLU、Leaky ReLU、Parametric ReLU (PReLU)、ReLU6、Scaled Exponential Linear Unit (SELU)、Swish、Mish。
● 後處理：NMS、Soft NMS、DIoU NMS。
● 邊框回歸：IoU、GIoU、CIoU、DIoU。
```

## 評估指標

### 計算mAP

- 原始標題：計算mAP
- 標籤：[學術]論文
- 日期：建立 2021年5月7日，編輯 2021年5月9日
- 圖片：2 張（深色終端機截圖，顯示各類別偵測數、AP 值與 mean average precision (mAP@0.50) = 0.494820（49.48%）、Total Detection Time: 106 Seconds）

```
訓練出神經網路，會需要統計物件的平均精度AP(average precision)，mAP就是所有物件的平均平均值，如圖 17，將近50%的辨識率。
關於圖 17中的數據說明如下，TP 是船舶模型判斷為船舶的統計量；FP 不是船舶且被模型判斷為船舶的統計量；FN 是船舶但被模型判為不是船舶的統計量。
Precision為被判斷為船舶的統計量：
Precision=TP+FP (1)
Recall為資料中為船舶的統計量：
Recall=TP+FN (2)
依據Recall∈0,0.1,0.2,…,1，11個的地方的Precision的最大值的方程式如下：
AP=1/11 ∑_{r∈{0,0.1,0.2,…,1}} [AP_r] (3)
AP_r=1/11 ∑_{r∈{0,0.1,0.2,…,1)} P_"interp" (r) (4)
P_"interp" (r)=(max)_{r̃≥r} p(r̃) (5)

IoU(intersection over union)為兩個船舶影像重疊(overlap)的面積比例：
IoU=" Area of Overlap " /" Area of Union " (6)
```

### MAP(mean average precision)

- 原始標題：MAP(mean average precision)
- 標籤：LV.3 [YOLOv4]
- 日期：建立 2021年12月9日，編輯 2021年12月10日
- 圖片：1 張（偵測結果終端機截圖，黑底白字）：

```
detections_count = 3339, unique_truth_count = 1249
class_id = 0, name = ore carrier, ap = 53.47% (TP = 277, FP = 261)
class_id = 1, name = container ship, ap = 52.18% (TP = 160, FP = 153)
class_id = 2, name = bulk cargo carrier, ap = 53.63% (TP = 229, FP = 237)
class_id = 3, name = general cargo ship, ap = 49.56% (TP = 101, FP = 103)
class_id = 4, name = fishing boat, ap = 45.87% (TP = 203, FP = 254)
class_id = 5, name = passenger ship, ap = 41.86% (TP = 42, FP = 73)

for conf_thresh = 0.25, precision = 0.48, recall = 0.81, F1-score = 0.61
for conf_thresh = 0.25, TP = 1012, FP = 1081, FN = 237, average IoU = 40.78 %
IoU threshold = 50 %, used Area-Under-Curve for each unique Recall
mean average precision (mAP@0.50) = 0.494280, or 49.43 %
Total Detection Time: 106 Seconds
```

```
均值平均精度，每一個類別都可以根據recall和precision繪製一條曲線，那麼AP就是該曲線下的面積，而mAP是多個類別AP的平均值，這個值介於0到1之間，且越大越好。這個指標是目標檢測演算法最為重要的一個。
```

### IOU(Intersection over Union)

- 原始標題：IOU(Intersection over Union)
- 標籤：LV.3 [YOLOv4]
- 日期：建立 2021年12月9日，編輯 2021年12月21日
- 圖片：1 張（示意圖：上方為 A、B 兩框重疊圖，下方為重疊度（IOU）計算公式，公式為 IoU = Area of Overlap / Area of Union）

```
IOU表示兩個覆蓋再一起的bounding box重疊值，得出來的數據所標註的框與人為標註的框相似度較低時，得出來的boundingbox的參數可信度就會比較高。
框中的A、B重疊值IOU的公式為：
IOU=(A∩B)/(A∪B)
```

### mAP

- 原始標題：mAP
- 標籤：[學術]論文
- 日期：建立 2021年5月1日，編輯 2021年5月4日
- 圖片：2 張（深色終端機／程式碼截圖，畫面文字密集）

```
將每個物件辨識度
```

## 資料增強腳本

### 腳本

- 原始標題：腳本
- 標籤：LV.3 [YOLOv4]
- 日期：建立 2021年12月8日
- 說明：影像資料增強（augmentation）函式集，程式碼逐字抄錄，原文如此。

```python
from PIL import Image, ImageEnhance, ImageOps, ImageDraw, ImageFilter, ImageChops
from random import randint, random, uniform
import math
import os, glob
import cv2
import numpy as np
import matplotlib.pyplot as plt
import imutils

def randomColor(image):
    random_factor = uniform(0.0, 0.5)
    color_image = ImageEnhance.Color(image).enhance(random_factor)
    random_factor = uniform(0.5, 1.5)
    brightness_image = ImageEnhance.Color(color_image).enhance(random_factor)
    random_factor = uniform(0.5, 1.5)
    contrast_image = ImageEnhance.Contrast(brightness_image).enhance(random_factor)
    random_factor = uniform(0.5, 1.5)
    sharpness_image = ImageEnhance.Sharpness(contrast_image).enhance(random_factor)
    return sharpness_image

def randomFlip(image):
    if randint(0, 1):
        return image.transpose(Image.FLIP_LEFT_RIGHT)
    else:
        return image

def randomRotate(image):
    angle = randint(-10, 10)
    return image.rotate(angle, expand=False)

def randomCrop(image, random_factor=0.1):
    width, height = image.size
    random_width = int(width * random_factor)
    random_height = int(height * random_factor)
    x = randint(0, random_width)
    y = randint(0, random_height)
    crop_area = (x, y, x + width - random_width, y + height - random_height)
    return image.crop(crop_area)

def convertToGray(image):
    return ImageOps.grayscale(image)

def randomNoise(image):
    image_array = np.array(image)
    noise = np.random.randint(0, 50, image_array.shape)
    noisy_image_array = image_array + noise
    noisy_image_array = np.clip(noisy_image_array, 0, 255).astype(np.uint8)
    return Image.fromarray(noisy_image_array)

def randomResize(image):
    width, height = image.size
    new_width = int(width * uniform(0.8, 1.2))
    new_height = int(height * uniform(0.8, 1.2))
    return image.resize((new_width, new_height))

def applyEdgeEnhancement(image):
    return image.filter(ImageFilter.EDGE_ENHANCE)

def applyGaussianBlur(image):
    return image.filter(ImageFilter.GaussianBlur(radius=uniform(0, 2)))

def applySharpen(image):
    return image.filter(ImageFilter.SHARPEN)

def applyEmboss(image):
    return image.filter(ImageFilter.EMBOSS)

def applyContour(image):
    return image.filter(ImageFilter.CONTOUR)

def applyFindEdges(image):
    return image.filter(ImageFilter.FIND_EDGES)

def randomBrightness(image):
    random_factor = uniform(0.5, 1.5)
    return ImageEnhance.Brightness(image).enhance(random_factor)

def randomContrast(image):
    random_factor = uniform(0.5, 1.5)
    return ImageEnhance.Contrast(image).enhance(random_factor)

def randomSharpness(image):
    random_factor = uniform(0.5, 1.5)
    return ImageEnhance.Sharpness(image).enhance(random_factor)

def randomInvert(image):
    if randint(0, 1):
        return ImageOps.invert(image)
    else:
        return image

def randomMirror(image):
    if randint(0, 1):
        return image.transpose(Image.FLIP_TOP_BOTTOM)
    else:
        return image

def randomTranslate(image):
    width, height = image.size
    dx = randint(-10, 10)
    dy = randint(-10, 10)
    return image.transform((width, height), Image.AFFINE, (1, 0, dx, 0, 1, dy))

def randomScale(image):
    width, height = image.size
    scale_factor = uniform(0.8, 1.2)
    new_width = int(width * scale_factor)
    new_height = int(height * scale_factor)
    return image.resize((new_width, new_height))

def randomShear(image):
    width, height = image.size
    shear_factor = uniform(-0.1, 0.1)
    return image.transform((width, height), Image.AFFINE, (1, shear_factor, 0, 0, 1, 0))

def randomPerspective(image):
    width, height = image.size
    coeffs = [uniform(-0.1, 0.1) for _ in range(8)]
    return image.transform((width, height), Image.PERSPECTIVE, coeffs, Image.BICUBIC)

def randomHue(image):
    hsv_image = image.convert("HSV")
    h, s, v = hsv_image.split()
    h = h.point(lambda p: (p + randint(-10, 10)) % 256)
    hsv_image = Image.merge("HSV", (h, s, v))
    return hsv_image.convert("RGB")

def randomSaturation(image):
    random_factor = uniform(0.5, 1.5)
    return ImageEnhance.Color(image).enhance(random_factor)

def randomChannelShift(image):
    image_array = np.array(image)
    shift = randint(-10, 10)
    image_array[:, :, 0] = np.clip(image_array[:, :, 0] + shift, 0, 255)
    image_array[:, :, 1] = np.clip(image_array[:, :, 1] + shift, 0, 255)
    image_array[:, :, 2] = np.clip(image_array[:, :, 2] + shift, 0, 255)
    return Image.fromarray(image_array)

def randomGamma(image):
    random_factor = uniform(0.5, 1.5)
    image_array = np.array(image)
    gamma_corrected = np.power(image_array / 255.0, random_factor) * 255.0
    gamma_corrected = np.clip(gamma_corrected, 0, 255).astype(np.uint8)
    return Image.fromarray(gamma_corrected)

def randomErode(image):
    image_array = np.array(image)
    kernel = np.ones((3, 3), np.uint8)
    eroded_image = cv2.erode(image_array, kernel, iterations=1)
    return Image.fromarray(eroded_image)

def randomDilate(image):
    image_array = np.array(image)
    kernel = np.ones((3, 3), np.uint8)
    dilated_image = cv2.dilate(image_array, kernel, iterations=1)
    return Image.fromarray(dilated_image)

def randomMorphology(image):
    image_array = np.array(image)
    kernel = np.ones((3, 3), np.uint8)
    morphed_image = cv2.morphologyEx(image_array, cv2.MORPH_OPEN, kernel)
    return Image.fromarray(morphed_image)

def randomCanny(image):
    image_array = np.array(image)
    gray_image = cv2.cvtColor(image_array, cv2.COLOR_RGB2GRAY)
    edges = cv2.Canny(gray_image, 100, 200)
    return Image.fromarray(edges)

def randomSobel(image):
    image_array = np.array(image)
    gray_image = cv2.cvtColor(image_array, cv2.COLOR_RGB2GRAY)
    sobel_x = cv2.Sobel(gray_image, cv2.CV_64F, 1, 0, ksize=3)
    sobel_y = cv2.Sobel(gray_image, cv2.CV_64F, 0, 1, ksize=3)
    sobel_combined = cv2.magnitude(sobel_x, sobel_y)
    sobel_combined = np.uint8(sobel_combined)
    return Image.fromarray(sobel_combined)

def randomLaplacian(image):
    image_array = np.array(image)
    gray_image = cv2.cvtColor(image_array, cv2.COLOR_RGB2GRAY)
    laplacian = cv2.Laplacian(gray_image, cv2.CV_64F)
    laplacian = np.uint8(np.absolute(laplacian))
    return Image.fromarray(laplacian)

def randomEqualizeHist(image):
    image_array = np.array(image)
    gray_image = cv2.cvtColor(image_array, cv2.COLOR_RGB2GRAY)
    equalized_image = cv2.equalizeHist(gray_image)
    return Image.fromarray(equalized_image)

def randomCLAHE(image):
    image_array = np.array(image)
    gray_image = cv2.cvtColor(image_array, cv2.COLOR_RGB2GRAY)
    clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
    clahe_image = clahe.apply(gray_image)
    return Image.fromarray(clahe_image)

def randomThreshold(image):
    image_array = np.array(image)
    gray_image = cv2.cvtColor(image_array, cv2.COLOR_RGB2GRAY)
    _, thresholded_image = cv2.threshold(gray_image, 127, 255, cv2.THRESH_BINARY)
    return Image.fromarray(thresholded_image)

def randomAdaptiveThreshold(image):
    image_array = np.array(image)
    gray_image = cv2.cvtColor(image_array, cv2.COLOR_RGB2GRAY)
    adaptive_thresholded_image = cv2.adaptiveThreshold(gray_image, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY, 11, 2)
    return Image.fromarray(thresholded_image)

def randomHoughLines(image):
    image_array = np.array(image)
    gray_image = cv2.cvtColor(image_array, cv2.COLOR_RGB2GRAY)
    edges = cv2.Canny(gray_image, 50, 150)
    lines = cv2.HoughLinesP(edges, 1, np.pi/180, threshold=100, minLineLength=100, maxLineGap=10)
    if lines is not None:
        for line in lines:
            x1, y1, x2, y2 = line[0]
            cv2.line(image_array, (x1, y1), (x2, y2), (0, 255, 0), 2)
    return Image.fromarray(image_array)

def randomHoughCircles(image):
    image_array = np.array(image)
    gray_image = cv2.cvtColor(image_array, cv2.COLOR_RGB2GRAY)
    circles = cv2.HoughCircles(gray_image, cv2.HOUGH_GRADIENT, 1, 20, param1=50, param2=30, minRadius=0, maxRadius=0)
    if circles is not None:
        circles = np.uint16(np.around(circles))
        for circle in circles[0, :]:
            cv2.circle(image_array, (circle[0], circle[1]), circle[2], (0, 255, 0), 2)
    return Image.fromarray(image_array)

def randomContour(image):
    image_array = np.array(image)
    gray_image = cv2.cvtColor(image_array, cv2.COLOR_RGB2GRAY)
    _, thresholded_image = cv2.threshold(gray_image, 127, 255, cv2.THRESH_BINARY)
    contours, _ = cv2.findContours(thresholded_image, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    cv2.drawContours(image_array, contours, -1, (0, 255, 0), 2)
    return Image.fromarray(image_array)

def randomDrawRectangle(image):
    image_array = np.array(image)
    height, width = image_array.shape[:2]
    x1 = randint(0, width // 2)
    y1 = randint(0, height // 2)
    x2 = randint(width // 2, width)
    y2 = randint(height // 2, height)
    cv2.rectangle(image_array, (x1, y1), (x2, y2), (0, 255, 0), 2)
    return Image.fromarray(image_array)

def randomDrawCircle(image):
    image_array = np.array(image)
    height, width = image_array.shape[:2]
    x = randint(0, width)
    y = randint(0, height)
    radius = randint(10, 50)
    cv2.circle(image_array, (x, y), radius, (0, 255, 0), 2)
    return Image.fromarray(image_array)

def randomDrawLine(image):
    image_array = np.array(image)
    height, width = image_array.shape[:2]
    x1 = randint(0, width)
    y1 = randint(0, height)
    x2 = randint(0, width)
    y2 = randint(0, height)
    cv2.line(image_array, (x1, y1), (x2, y2), (0, 255, 0), 2)
    return Image.fromarray(image_array)

def randomDrawText(image):
    image_array = np.array(image)
    text = "Hello, World!"
    font = cv2.FONT_HERSHEY_SIMPLEX
    cv2.putText(image_array, text, (10, 30), font, 1, (0, 255, 0), 2, cv2.LINE_AA)
    return Image.fromarray(image_array)
```

## 參考與資源

### （無標題）YOLO9000 連結筆記

- 原始標題：（空白，僅有連結預覽）
- 標籤：LV.3 [YOLOv4]
- 日期：建立 2021年12月8日
- 連結：https://arxiv.org/abs/1612.08242（YOLO9000: Better, Faster, Stronger）

```
https://arxiv.org/abs/1612.08242
```

### colab

- 原始標題：colab
- 標籤：LV.3 [YOLOv4]
- 日期：建立 2024年1月5日
- 連結：https://colab.research.google.com/drive/1MVmczupG2n_Er7gkOkRuA0pza4xvncgk?usp=sharing

```
https://colab.research.google.com/drive/1MVmczupG2n_Er7gkOkRuA0pza4xvncgk?usp=sharing
```

## 術語表

### 常用術語

- 原始標題：常用術語
- 標籤：LV.3 [YOLOv4]
- 日期：建立 2021年4月30日
- 內容：清單 70 項，全部未勾選，含音標與中文釋義，逐字抄錄。

- [ ] interpretation [ɪnˌtɜːprəˈteɪʃn] n. 說明；解釋；詮釋
- [ ] intuition [ˌɪntjuˈɪʃn] n. 直覺，直覺力
- [ ] moderation [ˌmɒdəˈreɪʃn] n. 適度；節制
- [ ] incremental [ˌɪŋkrəˈmentl] adj. 增加的
- [ ] swell [swel] v. 膨脹；腫脹；擴大 adj. 極好的
- [ ] twitter [ˈtwɪtə] n. 推特
- [ ] GAN [ɡæn] n. 敵對網路
- [ ] whole [həʊl] adj. 整個的；完全的；全部的 n. 整個；全部
- [ ] kinda [ˈkaɪndə] adv. 有點；稍微
- [ ] intro [ˈɪntrəʊ] n. 引言；介紹
- [ ] contemplate [ˈkɒntəmpleɪt] v. 沈思；仔細考慮；思索
- [ ] signpost [ˈsaɪnpəʊst] n. 路標
- [ ] invert [ɪnˈvɜːt] v. 使顛倒；倒置
- [ ] gradient [ˈɡreɪdiənt] n. 傾斜度；坡度；梯度
- [ ] incur [ɪnˈkɜː] v. 招致；引起；蒙受
- [ ] blatantly [ˈbleɪtəntli] adv. 炫耀地；喧鬧地
- [ ] plagiarize [ˈpleɪdʒəraɪz] v. 剽竊；抄襲
- [ ] multilabel classification 多標籤分類
- [ ] cross entropy 交叉熵
- [ ] prediction [prɪˈdɪkʃn] n. 預測；預言
- [ ] independent [ˌɪndɪˈpendənt] adj. 獨立的；自主的
- [ ] semantic [sɪˈmæntɪk] adj. 語義的
- [ ] newfangled [ˌnjuːˈfæŋɡld] adj. 新式的；新穎的
- [ ] stuff [stʌf] n. 東西；材料；原料
- [ ] residual [rɪˈzɪdjuəl] adj. 殘留的；剩餘的；殘差的
- [ ] accuracy [ˈækjərəsi] n. 精確；準確
- [ ] par [pɑː] n. 標準；常態
- [ ] weird [wɪəd] adj. 奇怪的；奇特的
- [ ] decent [ˈdiːsnt] adj. 得體的；像樣的；相當不錯的
- [ ] reversal [rɪˈvɜːsl] n. 反轉；逆轉；倒退
- [ ] comparatively [kəmˈpærətɪvli] adv. 比較地；相對地
- [ ] steal [stiːk] v. 偷竊；竊取
- [ ] alright [ɔːlˈraɪt] adj. 好的；沒問題的
- [ ] seriously [ˈsɪəriəsli] adv. 認真地；嚴重地
- [ ] eventually [ɪˈventʃuəli] adv. 最終；終於；最後
- [ ] cryptic [ˈkrɪptɪk] adj. 神秘的；隱密的
- [ ] collaboration [kəˌlæbəˈreɪʃn] n. 合作；協作
- [ ] harvest [ˈhɑːvɪst] v. 收穫；收割
- [ ] military [ˈmɪlətri] adj. 軍事的
- [ ] horrible [ˈhɒrəbl] adj. 可怕的；糟糕的
- [ ] questionable [ˈkwestʃənəbl] adj. 可疑的；有問題的
- [ ] owe [əʊ] v. 欠；虧欠；應該把……歸功於
- [ ] sneak [sniːk] v. 潛行；偷偷摸摸地做；偷偷溜走
- [ ] layout [ˈleɪaʊt] n. 佈局；安排
- [ ] also known as 亦稱為
- [ ] rebuttal [rɪˈbʌtl] n. 反駁；反駁證據
- [ ] commenter [ˈkɒmentə] n. 評論者
- [ ] Reddit is a well-known platform dedicated to sharing interesting content and engaging in discussions. Reddit 是一個以分享有趣內容和參與討論而聞名的知名平台。
- [ ] aggregation [ˌæɡrɪˈɡeɪʃn] n. 集合；聚集
- [ ] shout [ʃaʊt] v. 呼喊；喊叫
- [ ] hallway [ˈhɔːlweɪ] n. 走廊；門廳
- [ ] heartfelt [ˈhɑːtfelt] adj. 真誠的；衷心的
- [ ] invariably [ɪnˈveəriəbli] adv. 總是；不變地
- [ ] legend [ˈledʒənd] n. 傳奇；傳說
- [ ] admit [ədˈmɪt] v. 承認
- [ ] throw [θrəʊ] v. 拋；扔
- [ ] battle [ˈbætl] n. 戰鬥；戰役
- [ ] LOL [lɒl] interj. 大笑
- [ ] lash [læʃ] v. 猛擊；鞭打
- [ ] judas [ˈdʒuːdəs] n. 背叛者
- [ ] stake [steɪk] n. 賭注；利害關係
- [ ] deliberately [dɪˈlɪbərətli] adv. 故意地；蓄意地
- [ ] segmentation [ˌseɡmənˈteɪʃn] n. 分割；切分
- [ ] justification [ˌdʒʌstɪfɪˈkeɪʃn] n. 理由；辯護
- [ ] exaggeration [ɪɡˌzædʒəˈreɪʃn] n. 誇張；誇大
- [ ] discrepancy [dɪˈskrepənsi] n. 差異；不一致
- [ ] retcon [ˈretkɒn] n. 追溯連續性
- [ ] screw [skruː] v. 擰緊；扭歪
- [ ] hypothetical [ˌhaɪpəˈθetɪkl] adj. 假設的；假定的
- [ ] stupid [ˈstjuːpɪd] adj. 愚蠢的

## 模型比較圖

### （無標題）COCO AP / 推論時間比較圖記事

- 原始標題：（空白）
- 標籤：LV.3 [YOLOv4]
- 日期：建立 2021年4月30日
- 圖片：1 張（COCO AP 與推論時間比較圖：YOLOv3（粉紅星號）、RetinaNet-50（紫色）、RetinaNet-101（橘色）曲線；附方法對照表：SSD321 28.0/61、DSSD321 28.0/85、R-FCN 29.9/85、SSD513 31.2/125、DSSD513 33.2/156、FPN FRCN 36.2/172、RetinaNet-50-500 32.5/73、RetinaNet-101-500 34.4/90、RetinaNet-101-800 37.8/198、YOLOv3-320 28.2/22、YOLOv3-416 31.0/29、YOLOv3-608 33.0/51；圖帶 blog.csdn.net/chengyq116 浮水印）
- 內容：無標題、無內文，僅有上述 1 張圖片。

## 結果

評估指標一節的終端機輸出：6 類船舶（ore carrier、container ship、bulk cargo carrier、general cargo ship、fishing boat、passenger ship）的 AP 分別為 53.47%、52.18%、53.63%、49.56%、45.87%、41.86%；conf_thresh = 0.25 時 precision = 0.48、recall = 0.81、F1-score = 0.61，average IoU = 40.78%，mean average precision（mAP@0.50）= 0.494280（49.43%），detections_count = 3339，unique_truth_count = 1249，Total Detection Time: 106 Seconds。

## 小結

本筆記整理 YOLOv3／YOLOv4 的模型架構、評估指標計算方式與資料增強腳本，評估結果為 mAP@0.50 約 49.43%；模型比較圖與術語表附於文末，完整論文本文與實驗結果見 thesis-writing.md。

## 原文出處

- YOLO9000 原文：https://arxiv.org/abs/1612.08242（見「（無標題）YOLO9000 連結筆記」一則）
- YOLOv4 與 Scaled-YOLOv4 原文見 thesis-writing.md「參考論文文獻」一則（arXiv:2004.10934、arXiv:2011.08036）。

## 研究流程圖、思維圖、時間表

```mermaid
flowchart TD
    A["架設 YOLO 環境"] --> B["拍攝大量船舶照片"]
    B --> C["影像標註 Labeling"]
    C --> D["資料增強 Augmentation"]
    D --> E["製作訓練集"]
    E --> F["YOLO 深度學習網路訓練"]
    F --> G["輸出船舶辨識模型"]
    G --> H["測試船舶影像"]
    H --> I["計算 mAP 與 IoU"]
    I --> J["mAP 約 49.43%"]
```

```mermaid
mindmap
  root((YOLO 模型筆記))
    模型架構
      卷積神經網路
      Grid Cell 輸出
      Anchor Box
      Loss function
      FPN
      Residual Network
      YOLOv4 架構
        CSPDarknet53
        SPP 加 PAN
        YOLO HEAD
    YOLOv4 的貢獻與技巧
      Bag-of-Freebies
      Bag-of-Specials
      資料增強
      注意力機制
    評估指標
      mAP
      IoU
      Precision
      Recall
    資料增強腳本
      幾何變換
      色彩調整
      濾波與邊緣
    術語表
      常用術語 70 項
    模型比較圖
      COCO AP 與推論時間
```

```mermaid
timeline
    title YOLO 模型筆記時間線
    section 2021年4月
        2021-04-18 : 關於 YOLO 網路筆記
        2021-04-20 : 類神經網路架構筆記
        2021-04-20 : YOLOv4 貢獻筆記
        2021-04-30 : YOLOv3 架構筆記
        2021-04-30 : 常用術語筆記
        2021-04-30 : COCO 模型比較圖筆記
    section 2021年5月
        2021-05-01 : mAP 筆記
        2021-05-07 : YOLO 流程筆記
        2021-05-07 : 計算 mAP 筆記
    section 2021年12月
        2021-12-08 : YOLOv4 架構三部分筆記
        2021-12-08 : Bag-of-Freebies 與 Bag-of-Specials 筆記
        2021-12-08 : 資料增強腳本筆記
        2021-12-09 : MAP 與 IOU 筆記
    section 2022年
        2022-02-12 : k-means bounding box priors 筆記編輯
    section 2024年
        2024-01-05 : Colab 連結筆記
```
