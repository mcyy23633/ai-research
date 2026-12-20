# 自動船舶監測系統

## Automatic Ship Monitoring System (English)

Thesis link：https://hdl.handle.net/11296/stzf7g

## Thesis Information

| Item | Detail |
|---|---|
| Title | 自動船舶監測系統 |
| English title | Automatic Ship Monitoring System |
| Thesis link | https://hdl.handle.net/11296/stzf7g |
| Degree | Master's thesis |
| Year | 2023 |
| Language | Chinese |
| Research topics | YOLO real-time object detection, AIS vessel identification, QGIS map cross-checking, ship monitoring and alerts |
| Keywords | YOLO; Convolutional Neural Network (CNN); object detection; AIS; QGIS; mAP; edge computing; humanoid robot vision; universal scan; 3D modeling; digital twin |
| Author / advisor | Masked |


> Author and advisor names are masked. This paper includes scientific/technical nomenclature, mathematical formulations, and a paper structure. Chinese version: [PAPER.md](PAPER.md); concise version: [CONCISE.md](CONCISE.md).

### Abstract
This study builds an automatic ship monitoring system based on YOLO (You Only Look Once), a real-time object detection Convolutional Neural Network (CNN), combined with the Automatic Identification System (AIS) for vessel identity cross-checking. Original experiments with YOLOv3 reached mAP@IoU=0.50 of 90.66% on 10 ship classes and 49.43% on 6 fine-grained classes. Retraining in 2026 with YOLO26n on a cleaned dataset (3,579 pairs, 7,321 boxes) achieved mAP50 97.16%, mAP50-95 80.55%, Precision 93.38%, Recall 92.43%, and 52.89 FPS. A follow-up round adding pseudo-labelled video frames (train 8,831 / val 526) kept mAP50 nearly flat at 97.09% while raising Recall to 95.36% and weakest-class ship_4 Recall from 77.64% to 85.1%.

**Keywords**: YOLO; Convolutional Neural Network (CNN); object detection; AIS; mAP; edge computing; humanoid robot vision

### 1. Introduction
Traditional ship monitoring relies on human lookout and easily misses distant small vessels and night targets. This system detects vessel position and class from camera imagery automatically and cross-checks identity with AIS data to produce monitoring alerts. The same pipeline transfers to humanoid robot vision for recognizing people, objects, and obstacles.

### 2. Nomenclature
| Term | Definition |
|---|---|
| You Only Look Once (YOLO) | Real-time detector predicting boxes and classes in one forward pass |
| Convolutional Neural Network (CNN) | Deep architecture of convolution, pooling, and fully connected layers |
| Automatic Identification System (AIS) | Vessel broadcast system for identity, position, and heading |
| Intersection over Union (IoU) | Overlap ratio between predicted and ground-truth boxes |
| mean Average Precision (mAP) | Mean of per-class Average Precision |
| Non-Maximum Suppression (NMS) | Removal of duplicate detection boxes |
| Anchor-free detection | Direct box prediction without preset anchor boxes |
| ByteTrack | Multi-object tracking across frames |
| ONNX / TensorRT | Model exchange format / edge inference acceleration |

### 3. Methodology
Pipeline: image collection → annotation → data cleaning → training → validation → inference → AIS cross-check → alert.

#### 3.1 Mathematical Formulation
A bounding box is $b=(x,y,w,h)$ with confidence:
$$C = P(\text{object}) \times \text{IoU}_{\text{pred}}^{\text{truth}}$$

Intersection over Union:
$$\text{IoU}=\frac{|B_p \cap B_g|}{|B_p \cup B_g|}$$

Precision, Recall, and F1-score:
$$\text{Precision}=\frac{TP}{TP+FP},\quad \text{Recall}=\frac{TP}{TP+FN},\quad F_1=\frac{2\cdot\text{Precision}\cdot\text{Recall}}{\text{Precision}+\text{Recall}}$$

Average Precision and mean Average Precision:
$$AP=\int_0^1 P(R)\,dR,\quad mAP=\frac{1}{N}\sum_{i=1}^{N} AP_i$$

Complete IoU (CIoU) box regression loss:
$$\mathcal{L}_{CIoU}=1-\text{IoU}+\frac{\rho^2(b,b^{gt})}{c^2}+\alpha v$$

Speed and latency:
$$FPS=\frac{\text{frames}}{\text{seconds}},\quad \text{Latency (ms)}=\frac{1000}{FPS}$$

#### 3.2 Training Configuration
YOLO26n, Ultralytics 8.4.245, PyTorch 2.6.0+cu124, Python 3.12.10, NVIDIA GeForce RTX 3080; epochs=100, imgsz=640, batch=16, patience=20, cache=ram, automatic mixed precision (amp); train 3,043 / val 536, seed=42.

### 4. Experimental Results
| Experiment | Model | Classes | mAP50 | Precision | Recall |
|---|---|---|---|---|---|
| A (original thesis) | YOLOv3 | 10 | 90.66% | 0.91 | 0.84 |
| B (original thesis) | YOLOv3/v4 era | 6 | 49.43% | 0.48 | 0.81 |
| C (2026 retraining) | YOLO26n | 6 (ship_0-ship_5) | **97.16%** | **0.9338** | **0.9243** |
| E (2026 pseudo-labelled video expansion) | YOLO26n | 6 (ship_0-ship_5) | **97.09%** | **0.9385** | **0.9536** |

Experiment C details: mAP50-95 80.55%, F1 0.9279, model size 5.193 MiB, 2,536,316 parameters, 5.4 GFLOPs, batch-1 measured 52.89 FPS (18.91 ms/frame latency). Class ship_0 has only 1 box in the full dataset and no validation instance, so it cannot be evaluated; ship_4 is weakest (AP50 0.915).

### 4.1 YOLOv4 Measured Baseline (2026-12-20, Experiment D)
Zero-shot inference with locally archived YOLOv4 COCO pretrained weights (Darknet, 257,717,640 bytes, ~245.8 MiB) on the same validation set (536 images, 1,077 boxes, 6 classes collapsed to boat), OpenCV 4.10 DNN CPU, 416x416, conf=0.25, IoU=0.50: AP50 **88.20%**, Precision **0.7596**, Recall **0.9155**, F1 **0.8303**, TP=986, FP=312, FN=91, mean confidence 0.621, 3.14 FPS (319 ms/image, CPU). Note: COCO pretrained without ship fine-tuning, unlike Experiment C YOLO26n ship fine-tuned (97.16%, 5.193 MiB, 52.89 FPS GPU); conditions differ and must not be conflated. Value: old architecture already has usable recall zero-shot, but false positives (FP=312) and model size (~47x) lag clearly.

**Recommendations**: (1) deploy YOLO26n edge build; keep YOLOv4 for history/teaching; (2) if v4 is required, fine-tune on ship data, calibrate conf threshold, accelerate with TensorRT FP16; (3) old Darknet CUDA binary outputs all zeros on RTX 3080 (suspected arch incompatibility); reproduce with OpenCV 4.x DNN or rebuild Darknet; OpenCV 5 removed readNetFromDarknet.

### 4.2 Follow-up: Pseudo-labelled Video Expansion (2026-12-20, Experiment E)

Pipeline: 9,086 frames retained from 70 ship videos; the Experiment C model pseudo-labelled 5,844 frames with 10,786 boxes. After merging and deduplication, dataset_next contains train 8,831 (3,023 cleaned annotations + 5,808 pseudo-labelled video frames) / val 526. Training settings matched Experiment C for comparability (YOLO26n, up to 100 epochs, imgsz=640, batch=16, patience=20, cache=ram, amp, workers=0, seed=42; Ultralytics 8.4.245, PyTorch 2.6.0+cu124, Python 3.12.10, RTX 3080). Training early-stopped at epoch 90 with best epoch 70 after about 3.348 hours.

| Metric | Experiment C (clean) | Experiment E (dataset_next) | Difference |
|---|---:|---:|---:|
| Training images | 3,043 | 8,831 | about 2.9x |
| Validation images | 536 | 526 | slightly different set |
| mAP50 | 97.16% | **97.09%** | -0.07 pp, nearly flat |
| mAP50-95 | 80.55% | **81.11%** | +0.56 pp, tighter boxes |
| Precision | 93.38% | **93.85%** | +0.47 pp, slightly fewer false positives |
| Recall | 92.43% | **95.36%** | +2.93 pp, clearly fewer misses |
| F1 | 92.79% | **about 94.54%** | +1.75 pp |
| FPS (batch 1) | 52.89 | not measured | not directly comparable |

Per-class AP50: ship_1 0.986, ship_2 0.999, ship_3 0.963, ship_4 **0.926** (Recall **0.851**, up from AP50 0.915 / Recall 0.776 in Experiment C), ship_5 0.980; ship_0 still has no validation instance and cannot be evaluated, which is a data gap rather than a model result. Interpretation: mAP50 is already near a 97% ceiling, pseudo-labels carry noise, and the validation set differs slightly, so flat mAP50 is not a regression; the real gain is Recall and the weakest class ship_4, which matters more for monitoring (missing fewer vessels) than another 0.1 pp of mAP50. Class names remain ship_0-ship_5 because the original ship-type mapping is unverified.

### 5. Discussion and Limitations
Waves may be misclassified as vessels; distant small ships yield lower confidence; class imbalance makes rare ship types unreliable; single-image confidence is not overall mAP. Experiment E has merged pseudo-labelled video frames; its validation set differs slightly from Experiment C (526 vs 536 images) and pseudo-labels carry model bias, so an independent scene/time-split test set is still needed to prevent data leakage and overestimated generalization.

### 6. Conclusion
Modern YOLO26n outperforms the original thesis model in accuracy, speed, and model size. The ship monitoring pipeline transfers to humanoid robot vision and hospital environments for people, object, and obstacle recognition, deployed in real time via edge computing (ONNX to TensorRT, FP16).

### Extension: Universal Scan, 3D Modeling and Digital Twin
Ship detection will not gain more data, so the main line moves to a general version: Universal Scan, built on the image-recognition app, recognizes all things (people, objects, ships, equipment, obstacles, environment) and builds 3D models of scanned targets (PLY point cloud, OBJ mesh, glTF scene), synchronized as a digital twin for both humans (QGIS map and info panel, phone location as observation point) and robots (structured JSON, obstacle and grasp inputs). Binding to this paper, pipeline, dual modes, metrics and honest limits: [../vision-platform/docs/UNIVERSAL-SCAN-3D-TWIN.md](../vision-platform/docs/UNIVERSAL-SCAN-3D-TWIN.md). Single-image 3D is an estimate; accurate modeling needs multi-view images or depth sensing; low confidence never triggers physical robot action.

### Interactive Demo: Image Recognition App

<p align="center"><img src="images/app-concept.svg" width="900" alt="Image recognition app concept: camera ship detection, ship info panel, QGIS map"></p>
<p align="center"><i>Figure: target UI concept for the image recognition app (generated mockup, not a measured screenshot; ship name, identifiers and coordinates masked; values are layout illustration only).</i></p>

Readers can experience this research directly: **[Open the Image Recognition App](https://muse.ai/s/ying-xiang-bian-shi-app-xdxs7alxevxtqxoxz/UIRwKhNxt2lHzsvPeSQOyo1KGzt1q6-vX6j6br0FPwI)**

How to use: (1) open the link on a phone or desktop browser; (2) allow camera and location permissions (location feeds the QGIS mini-map showing your current position); (3) point the camera at people, everyday objects or ships for real-time boxes with class and confidence, with class filters and a confidence threshold; uploading a photo also works. When a ship is detected, the top-right panel shows ship analysis and information, the QGIS mini-map shows phone location and the estimated ship position, and GeoJSON can be exported for QGIS; screenshots support manual AIS comparison.

Honest limits: in-app ship position is estimated from observation point (phone location) plus bearing and distance, and is labeled as an **estimate, not live AIS position**; commercial AIS maps are not scraped without authorization and are for manual screenshot comparison only. The app is an interactive demonstration of the paper pipeline (detect, track, decide, QGIS comparison); its demo model differs from the Experiment C YOLO26n ship fine-tuned model, and in-app confidence is not the paper mAP.

### References (selected)
- Redmon, J. et al. You Only Look Once: Unified, Real-Time Object Detection. CVPR 2016.
- Bochkovskiy, A. et al. YOLOv4: Optimal Speed and Accuracy of Object Detection. arXiv:2004.10934, 2020.
- Ultralytics YOLO documentation, 2026.
