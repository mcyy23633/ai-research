# TensorFlow 筆記

碩士期間的 TensorFlow 環境與物件偵測 API 筆記。

## 摘要

本筆記收錄碩士期間的 TensorFlow 環境與物件偵測 API 筆記：Windows 上以 Anaconda 搭建 TensorFlow-GPU 環境（CUDA、cuDNN）、在樹莓派上編譯 TensorFlow 原始碼、物件偵測 API 的啟動方式，以及 TensorFlow 官方教學與資料科學網站連結。筆記日期自 2018年11月至 2024年4月。

## 關鍵字

TensorFlow、TensorFlow-GPU、CUDA、cuDNN、Anaconda、物件偵測 API、Raspberry Pi

## 背景

本筆記為碩士論文「基於YOLO模型之自動船舶監測系統」（見 thesis-writing.md）研究期間的工具筆記：論文以深度學習模型辨識船舶影像，需要在 Windows GPU 環境與樹莓派上搭建 TensorFlow 並使用物件偵測 API。樹莓派上的完整教學見電腦視覺筆記 [raspberry-pi-tensorflow-object-detection.md](../computer-vision/raspberry-pi-tensorflow-object-detection.md)。

## 環境安裝

### Windows 搭建Tensorflow-GPU 環境(Anaconda + Tensorflow-GPU+ CUDA+ cuDNN)

- 原始標題：Windows 搭建Tensorflow-GPU 環境(Anaconda + Tensorflow-GPU+ CUDA+ cuDNN)
- 標籤：LV.3 [Tensorflow]
- 日期：建立 2020年4月7日
- 連結：https://medium.com/%E9%9B%9E%E9%9B%9E%E8%88%87%E5%85%94%E5%85%94%E7%9A%84%E5%B7%A5%E7%A8%8B%E4%B8%96%E7%95%8C/ml-note-windows-%E6%90%AD%E5%BB%BAtensorflow-gpu-%E7%92%B0%E5%A2%83-anaconda-tensorflow-gpu-cuda-cudnn-a047c0f275f4

```
https://medium.com/%E9%9B%9E%E9%9B%9E%E8%88%87%E5%85%94%E5%85%94%E7%9A%84%E5%B7%A5%E7%A8%8B%E4%B8%96%E7%95%8C/ml-note-windows-%E6%90%AD%E5%BB%BAtensorflow-gpu-%E7%92%B0%E5%A2%83-anaconda-tensorflow-gpu-cuda-cudnn-a047c0f275f4
```

### 在树莓派设备上编译 tensorflow 源代码

- 原始標題：在树莓派设备上编译 tensorflow 源代码
- 標籤：LV.3 [Tensorflow]
- 日期：建立 2020年4月4日
- 連結：https://www.tensorflow.org/install/source_rpi?hl=zh-cn

```
https://www.tensorflow.org/install/source_rpi?hl=zh-cn
```

## 物件偵測 API

### 對象檢測API啟動方式

- 原始標題：對象檢測API啟動方式
- 標籤：LV.3 [Tensorflow]
- 日期：建立 2020年4月6日

```bash
- [ ] cd /home/pi/tensorflow1/models/research/object_detection
- [ ] python3 Object_detection_picamera.py
- [ ] python3 Object_detection_picamera.py --usbcam
```

樹莓派上的 TensorFlow 物件檢測完整教學已收錄在電腦視覺筆記：[在 Raspberry Pi 上設置 TensorFlow 物件檢測 API](../computer-vision/raspberry-pi-tensorflow-object-detection.md)。

## 相關網站

### 相關網站

- 原始標題：相關網站
- 標籤：LV.3 [Tensorflow]
- 日期：建立 2018年11月19日，編輯 2024年4月1日
- 連結：https://www.tensorflow.org/tutorials/

```
[ ] https://www.tensorflow.org/tutorials/
```

### 資料科學・機器・人

- 原始標題：資料科學・機器・人
- 標籤：LV.3 [Tensorflow]
- 日期：建立 2020年5月22日
- 連結：https://brohrer.mcknote.com/zh-Hant/

```
https://brohrer.mcknote.com/zh-Hant/
```

## 小結

本筆記整理 TensorFlow 在 Windows GPU 環境與樹莓派上的安裝方式與物件偵測 API 啟動指令，相關教學連結見「參考資料」；樹莓派實作細節見電腦視覺筆記。

## 參考資料

- Windows 搭建 TensorFlow-GPU 環境（Anaconda + TensorFlow-GPU + CUDA + cuDNN）：https://medium.com/%E9%9B%9E%E9%9B%9E%E8%88%87%E5%85%94%E5%85%94%E7%9A%84%E5%B7%A5%E7%A8%8B%E4%B8%96%E7%95%8C/ml-note-windows-%E6%90%AD%E5%BB%BAtensorflow-gpu-%E7%92%B0%E5%A2%83-anaconda-tensorflow-gpu-cuda-cudnn-a047c0f275f4
- 在樹莓派上編譯 TensorFlow 原始碼：https://www.tensorflow.org/install/source_rpi?hl=zh-cn
- TensorFlow 官方教學：https://www.tensorflow.org/tutorials/
- 資料科學・機器・人：https://brohrer.mcknote.com/zh-Hant/
- 樹莓派 TensorFlow 物件檢測教學：[raspberry-pi-tensorflow-object-detection.md](../computer-vision/raspberry-pi-tensorflow-object-detection.md)

## 研究流程圖、思維圖、時間表

```mermaid
flowchart TD
    A["選擇平台"] --> B["Windows GPU 環境"]
    A --> C["樹莓派"]
    B --> D["安裝 Anaconda"]
    D --> E["安裝 TensorFlow-GPU"]
    E --> F["安裝 CUDA 與 cuDNN"]
    C --> G["編譯 TensorFlow 原始碼"]
    F --> H["啟動物件偵測 API"]
    G --> H
    H --> I["樹莓派相機偵測"]
    H --> J["USB 相機偵測"]
```

```mermaid
mindmap
  root((TensorFlow 筆記))
    環境安裝
      Windows GPU 環境
        Anaconda
        TensorFlow-GPU
        CUDA
        cuDNN
      樹莓派編譯原始碼
    物件偵測 API
      樹莓派相機偵測
      USB 相機偵測
    相關網站
      TensorFlow 官方教學
      資料科學與機器學習
```

```mermaid
timeline
    title TensorFlow 筆記時間線
    section 2018年
        2018-11-19 : 相關網站筆記建立
    section 2020年4月
        2020-04-04 : 樹莓派編譯 TensorFlow 原始碼筆記
        2020-04-06 : 物件偵測 API 啟動方式筆記
        2020-04-07 : Windows TensorFlow-GPU 環境筆記
    section 2020年5月
        2020-05-22 : 資料科學與機器學習網站筆記
    section 2024年
        2024-04-01 : 相關網站筆記編輯
```
