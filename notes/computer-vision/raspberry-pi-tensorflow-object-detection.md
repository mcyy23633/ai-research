# 【Raspberry Pi 4】TensorFlow 物件檢測 API 安裝教學

**原文日期：2020-04-06。原文：[【Raspberry Pi 4】【python】【openCV】【TensorFlow】對象檢測API安裝教學](https://mcyy23633.blogspot.com/2020/04/raspberry-pi-4pythonopencvtensorflowapi.html)**
**來源：部落格「DR工坊」搬遷。原文主要翻譯自 EdjeElectronics 的教學：[TensorFlow-Object-Detection-on-the-Raspberry-Pi](https://github.com/EdjeElectronics/TensorFlow-Object-Detection-on-the-Raspberry-Pi)，步驟和圖片出處以該專案為準。**

在 Raspberry Pi 上裝 TensorFlow 物件檢測 API，用 SSDLite-MobileNet 模型跑即時物件檢測。
當年在 Raspberry Pi 3 上可以跑到 1 FPS 以上。

## 摘要

本筆記記錄 2020-04-06 發表於部落格「DR工坊」的 Raspberry Pi 4 TensorFlow 物件檢測 API 安裝教學：在 Raspberry Pi 上安裝 TensorFlow 與 OpenCV、編譯 Protobuf、設置 PYTHONPATH，下載 SSDLite-MobileNet 模型跑即時物件檢測；當年在 Raspberry Pi 3 上可以跑到 1 FPS 以上。

## 關鍵字

Raspberry Pi、TensorFlow、物件檢測 API、SSDLite-MobileNet、OpenCV、Protobuf、邊緣裝置

## 背景

本筆記為部落格「DR工坊」2020-04-06 的文章搬遷（見文首原文連結），原文主要翻譯自 EdjeElectronics 的教學，步驟和圖片出處以該專案為準。這是 2020 年在邊緣裝置上跑物件檢測的紀錄，跟現在的 YOLO、Jetson Thor 路線是同一件事（見「跟現在的關係」一節）。

## 1. 更新 Raspberry Pi

```bash
sudo apt-get update
sudo apt-get dist-upgrade
```

## 2. 安裝 TensorFlow

```bash
pip3 install tensorflow
sudo apt-get install libatlas-base-dev
```

再裝 TensorFlow 物件檢測 API 會用到的依賴：

```bash
sudo pip3 install pillow lxml jupyter matplotlib cython
sudo apt-get install python-tk
```

## 3. 安裝 OpenCV

TensorFlow 的物件檢測範例通常用 matplotlib 顯示圖像，但原文作者偏好 OpenCV，
用起來更簡單，出錯的可能也較小。先裝依賴：

```bash
sudo apt-get install libjpeg-dev libtiff5-dev libjasper-dev libpng12-dev
sudo apt-get install libavcodec-dev libavformat-dev libswscale-dev libv4l-dev
sudo apt-get install libxvidcore-dev libx264-dev
sudo apt-get install qt4-dev-tools libatlas-base-dev
```

再裝 OpenCV：

```bash
sudo pip3 install opencv-python
```

## 4. 編譯並安裝 Protobuf

```bash
sudo apt-get install protobuf-compiler
protoc --version
```

## 5. 設置 TensorFlow 目錄結構和 PYTHONPATH

```bash
mkdir tensorflow1
cd tensorflow1
git clone --depth 1 https://github.com/tensorflow/models.git
```

修改 `.bashrc`，在最後一行加上：

```bash
export PYTHONPATH=$PYTHONPATH:/home/pi/tensorflow1/models/research:/home/pi/tensorflow1/models/research/slim
```

存檔後關掉再重開終端機。接著用 protoc 編譯物件檢測 API 的 `.proto` 檔：

```bash
cd /home/pi/tensorflow1/models/research
protoc object_detection/protos/*.proto --python_out=.
```

## 6. 檢測物體！

下載 SSDLite-MobileNet 模型（目前最快的模型，Pi 的處理器比較弱，要用輕的模型，
代價是準確度低一點）：

```bash
cd /home/pi/tensorflow1/models/research/object_detection
wget http://download.tensorflow.org/models/object_detection/ssdlite_mobilenet_v2_coco_2018_05_09.tar.gz
tar -xzvf ssdlite_mobilenet_v2_coco_2018_05_09.tar.gz
```

下載檢測腳本並執行：

```bash
wget https://raw.githubusercontent.com/EdjeElectronics/TensorFlow-Object-Detection-on-the-Raspberry-Pi/master/Object_detection_picamera.py
python3 Object_detection_picamera.py
```

用 USB 網路攝影機的話加 `--usbcam`：

```bash
python3 Object_detection_picamera.py --usbcam
```

腳本初始化最多約 30 秒，之後會開一個視窗顯示相機即時畫面，
畫面裡的物體會被框起來。注意：如果打算長時間跑（超過 5 分鐘），
一定要在 Pi 的主 CPU 上裝散熱器，不然過熱會關機。

## 跟現在的關係

- 這是 2020 年在邊緣裝置上跑物件檢測的紀錄，跟現在的 YOLO、Jetson Thor 路線是同一件事。
- 當年 SSDLite 在 Pi 3 上只有 1 FPS 以上，現在 Thor 上的即時推理完全是另一個量級。
- 人形機器人的眼睛要會的東西，就是從這裡開始的。

## 結果

按教學步驟可在 Raspberry Pi 上跑起 SSDLite-MobileNet 即時物件檢測：檢測腳本初始化最多約 30 秒，之後開一個視窗顯示相機即時畫面，畫面裡的物體會被框起來；當年在 Raspberry Pi 3 上可以跑到 1 FPS 以上。注意：長時間跑（超過 5 分鐘）一定要在 Pi 的主 CPU 上裝散熱器，不然過熱會關機。

## 小結

本筆記記錄從系統更新、TensorFlow 與 OpenCV 安裝、Protobuf 編譯、PYTHONPATH 設置到模型與檢測腳本下載的完整流程，步驟見第 1–6 節；當年 SSDLite 在 Pi 3 上只有 1 FPS 以上，現在 Thor 上的即時推理完全是另一個量級（見「跟現在的關係」）。

## 參考資料

- 部落格原文：對象檢測API安裝教學（2020-04-06），https://mcyy23633.blogspot.com/2020/04/raspberry-pi-4pythonopencvtensorflowapi.html
- EdjeElectronics：TensorFlow-Object-Detection-on-the-Raspberry-Pi，https://github.com/EdjeElectronics/TensorFlow-Object-Detection-on-the-Raspberry-Pi
- SSDLite-MobileNet 模型：http://download.tensorflow.org/models/object_detection/ssdlite_mobilenet_v2_coco_2018_05_09.tar.gz
- 檢測腳本：https://raw.githubusercontent.com/EdjeElectronics/TensorFlow-Object-Detection-on-the-Raspberry-Pi/master/Object_detection_picamera.py

## 研究流程圖、思維圖、時間表

```mermaid
flowchart TD
    A["更新 Raspberry Pi"] --> B["安裝 TensorFlow"]
    B --> C["安裝 OpenCV"]
    C --> D["編譯安裝 Protobuf"]
    D --> E["設置目錄與 PYTHONPATH"]
    E --> F["下載 SSDLite-MobileNet 模型"]
    F --> G["下載檢測腳本"]
    G --> H{"使用 USB 攝影機"}
    H -- 是 --> I["執行腳本加 usbcam 參數"]
    H -- 否 --> J["執行 Pi Camera 腳本"]
    I --> K["即時畫面框出物體"]
    J --> K
```

```mermaid
mindmap
  root((Raspberry Pi TensorFlow 物件檢測))
    環境準備
      系統更新
      TensorFlow
      OpenCV
      Protobuf
    模型
      SSDLite-MobileNet
      輕量快速
      準確度較低
    檢測執行
      Pi Camera
      USB 攝影機
      即時畫面
    硬體注意
      Pi 3 約 1 FPS 以上
      長時間運作需散熱
    關連
      邊緣裝置物件檢測
      YOLO 與 Jetson Thor
```

```mermaid
timeline
    title Raspberry Pi TensorFlow 物件檢測
    section 2020 年
      2020-04-06 : 部落格原文發表
      2020-04-06 : SSDLite-MobileNet 即時檢測教學
```
