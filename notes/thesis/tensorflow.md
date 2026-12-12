# TensorFlow 筆記

碩士期間的 TensorFlow 環境與物件偵測 API 筆記。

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
