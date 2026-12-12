# OpenCV 與樹莓派：安裝、相機、USB 攝影機

## 摘要

本筆記收錄 2018–2024 年的 9 則 OpenCV 與樹莓派筆記（Google Keep 搬遷，標籤 LV.2 [OpenCV]）：樹莓派安裝 OpenCV、研究流程、USB 攝影頭錄影與拍照、免驅動 USB 攝影鏡頭與官方攝影頭（Sony IMX219）規格、TensorFlow 物件檢測教學，以及 Teachable Machine 網頁版影像辨識。

## 關鍵字

Raspberry Pi、OpenCV、相機模組、IMX219、USB 攝影機、Teachable Machine、TensorFlow、邊緣裝置

## 背景

本筆記為 Google Keep 搬遷的 OpenCV 與樹莓派筆記（2018–2024，標籤 LV.2 [OpenCV]）。樹莓派是邊緣視覺的實作平台：裝上 OpenCV 與攝影機，就能在裝置端做影像擷取與物件檢測；同一主題的完整安裝教學見 computer-vision/raspberry-pi-tensorflow-object-detection.md。

## 網頁版影像辨識（2024-05-02）

https://teachablemachine.withgoogle.com/train/image
https://teachablemachine.withgoogle.com/models/zKASRpxIj/
https://yisrealhung.github.io/

## 免驅動USB 攝影鏡頭（2020-05-16）

usb 免驅動攝像頭，支持所有的樹莓派版本
鏡頭焦距：F6.0MM
調焦範圍：20MM至極遠
視像解析度：640*480
長約3.8CM,寬約1.5CM 高約3CM,線可以拉長或縮短,最長65釐米

## 樹莓派官方攝影投規格（2020-05-16）

《規格》
圖像傳感器： 帶有內置紅外濾鏡的固定焦點模塊中的Sony IMX219圖像傳感器
解析度： 800萬像素
靜態圖片分辨率： 3280×2464
最大圖像傳輸速率： 1080p30；720p60；640x480p90
接口： 15針MIPI相機串行接口 (CSI-2)
鏡片尺寸： 1/4″
外形尺寸： 23 x 25 x 9毫米

## 在Raspberry Pi上設置TensorFlow.opencv.python對象檢測API的教程（2020-04-05）

https://github.com/EdjeElectronics/TensorFlow-Object-Detection-on-the-Raspberry-Pi

## 這裡介紹如何在 Raspberry Pi 上面安裝 OpenCV 函式庫（2018-06-11，編輯 2020-04-02）

https://www.pyimagesearch.com/2019/09/16/install-opencv-4-on-raspberry-pi-4-and-raspbian-buster/?fbclid=IwAR1FoBMdDCKHYIrQfEM37dlycL8Ek-iNyZHkCKPRxFaJ3ETwo5wOwqWqvg

## USB攝影頭（2019-06-12）

拍攝影片：

```bash
sudo apt-get update
sudo apt-get install ffmpeg
avconv -f video4linux2 -r 7 -s 640x480 -i /dev/video0 video0.avi
```

播放影片：

```bash
omxplayer -o hdmi video0.avi
```

拍照—安裝軟體：

```bash
sudo apt-get install fswebcam
```

拍照—抓取圖片：

```bash
fswebcam -r 640x480 image.jpg
```

## 研究流程（2018-10-01，編輯 2018-12-10）

☐ 安裝研究數據基礎的
☐ 安裝anaconda
☐ anaconda設定出新的環境
☐ 語法安裝設定openCV
☐ 測試攝影機
☐ 拍攝黑白方塊圖
☐

## 安裝openCV（2018-06-13）

http://atceiling.blogspot.com/2017/02/raspberry-pi-opencv.html

## 安裝openCV（2018-06-11）

```bash
sudo apt-get install libopencv-dev
```

## 結果

筆記記錄的具體做法與規格：USB 攝影頭以 ffmpeg（`avconv`）錄影、以 `fswebcam` 拍照；免驅動 USB 鏡頭解析度 640×480；官方攝影頭為 800 萬像素 Sony IMX219，靜態圖片解析度 3280×2464，最大圖像傳輸速率 1080p30。筆記未記錄實測的安裝耗時或檢測速度數據。

## 小結

本筆記整理樹莓派上安裝 OpenCV、接攝影機、錄影拍照與跑物件檢測的流程與硬體規格，連結與指令見各則原文；樹莓派上的 TensorFlow 物件檢測完整教學見 computer-vision/raspberry-pi-tensorflow-object-detection.md。

## 參考資料

- Teachable Machine（影像模型訓練）：https://teachablemachine.withgoogle.com/train/image
- Teachable Machine 模型：https://teachablemachine.withgoogle.com/models/zKASRpxIj/
- EdjeElectronics：TensorFlow-Object-Detection-on-the-Raspberry-Pi，https://github.com/EdjeElectronics/TensorFlow-Object-Detection-on-the-Raspberry-Pi
- 在 Raspberry Pi 上安裝 OpenCV 4（PyImageSearch）：https://www.pyimagesearch.com/2019/09/16/install-opencv-4-on-raspberry-pi-4-and-raspbian-buster/?fbclid=IwAR1FoBMdDCKHYIrQfEM37dlycL8Ek-iNyZHkCKPRxFaJ3ETwo5wOwqWqvg
- 樹莓派安裝 OpenCV（atceiling）：http://atceiling.blogspot.com/2017/02/raspberry-pi-opencv.html

## 研究流程圖、思維圖、時間表

```mermaid
flowchart TD
    A["安裝研究數據基礎"] --> B["安裝 Anaconda 與環境"]
    B --> C["安裝 OpenCV"]
    C --> D["測試攝影機"]
    D --> E["拍攝黑白方塊圖"]
    E --> F["USB 攝影頭拍攝與拍照"]
    F --> G["樹莓派官方攝影頭"]
    G --> H["TensorFlow 物件檢測"]
    H --> I["網頁版影像辨識"]
```

```mermaid
mindmap
  root((OpenCV 與樹莓派))
    安裝
      OpenCV 函式庫
      Anaconda 環境
      libopencv-dev
    攝影機
      USB 免驅動鏡頭
      官方攝影頭 IMX219
      ffmpeg 錄影
      fswebcam 拍照
    研究流程
      環境設定
      測試攝影機
      拍攝黑白方塊圖
    物件檢測
      TensorFlow API
      網頁版影像辨識
      Teachable Machine
```

```mermaid
timeline
    title OpenCV 與樹莓派
    section 2018 年
      2018-06-11 : 樹莓派安裝 OpenCV
      2018-06-13 : 安裝 OpenCV
      2018-10-01 : 研究流程
    section 2019 年
      2019-06-12 : USB 攝影頭
    section 2020 年
      2020-04-05 : TensorFlow 物件檢測教學
      2020-05-16 : 攝影鏡頭規格
    section 2024 年
      2024-05-02 : 網頁版影像辨識
```
