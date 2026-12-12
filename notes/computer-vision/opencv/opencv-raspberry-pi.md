# OpenCV 與樹莓派：安裝、相機、USB 攝影機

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
