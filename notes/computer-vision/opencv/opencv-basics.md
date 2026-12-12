# OpenCV 基礎：讀寫影像、視窗、像素操作

## 摘要

本筆記收錄 2018–2024 年的 19 則 OpenCV 基礎學習筆記（Google Keep 搬遷，標籤 LV.2 [OpenCV]）：影像處理的三個層次（影像處理／電腦視覺／AI 深度學習）、OpenCV 介紹，以及讀寫影像與影片、視窗操作、像素存取與修改、影像加法、影像轉向、攝影機驅動的程式碼與說明。

## 關鍵字

OpenCV、影像處理、電腦視覺、CNN、像素操作、VideoCapture、影像加法、影像轉向

## 背景

本筆記為 Google Keep 搬遷的 OpenCV 基礎筆記（2018–2024，標籤 LV.2 [OpenCV]）。OpenCV（Open Source Computer Vision Library）是由英特爾公司發起並參與開發的跨平台電腦視覺庫，以 BSD 授權條款授權發行，可用於開發即時的圖像處理、電腦視覺以及圖型識別程式（見「OpenCV」一則）。影像處理是後續特徵偵測與深度學習影像辨識的基礎（見「影像處理領域的三個層次」一則）。

## 影像處理領域的三個層次（2020-05-15，編輯 2024-03-07）

### 影像處理 / 影像預處理

影像最根本的技術，即是影像處理，影像處理是對圖像進行分析、加工、和處理，使其滿足視覺、心理與其他要求的技術：使用OpenCV將影像去雜訊、影像強化，來達到影像品質的改善；透過影像二值化，根據使用者的目的的需求，凸顯影像的形狀特徵等。因為我們得到的影像資料並不總是乾淨完美、量身訂做，尤其在AI運用上，好的訓練模型（準確的辨識率），終歸是基於有效的影像前處理/預處理上。

### 電腦視覺與特徵擷取

在有效的影像來源基礎建立後，我們來到了中階處理的層次，可以開始做初步判斷：這影像是圓是方是扁？電腦視覺技術始大顯身手。電腦視覺是一門研究如何使機器「看」的科學，目的在於建立與人類視覺系統相似的機器，可觀察、識別甚至可以理解並解釋所看到的世界。活用OpenCV函式庫實作電腦視覺演算法，能夠擷取特徵關鍵，如邊緣偵測、圓形偵測、角點偵測等影像偵測。以人臉來說，影像的指定位置會被轉換為特徵，經過分類器，我們抓到了人臉在哪裡？

### AI 深度學習與影像辨識

有了AI深度學習的加持，尤以深度學習卷積神經網絡(Convolutional Neural Networks，CNN)的推動，讓電腦視覺突破了幾十年來的瓶頸，更加大放異彩，應用場域也不斷在擴展當中。CNN能實現在影像處理的各種應用，我們可以善用各種工具套件，Tensorflow、Keras等 AI 工具建立深度學習（Deep Learning）模型，讓演算法去擷取影像特徵進行模型訓練，依據結果，在流程中的相應環節進行調整，讓機器實現「感知」的目的。也就是說，到了這個階段，機器已能夠認知、識別出，這張人臉是誰？

## OpenCV（2020-05-24）

OpenCV的全稱是Open Source Computer Vision Library，是一個跨平台的電腦視覺庫。OpenCV是由英特爾公司發起並參與開發，以BSD授權條款授權發行，可以在商業和研究領域中免費使用。OpenCV可用於開發即時的圖像處理、電腦視覺以及圖型識別程式。該程式庫也可以使用英特爾公司的IPP進行加速處理。

https://zh.wikipedia.org/wiki/OpenCV

## openCV追蹤影像常用（2020-12-21）

```python
讀取影象和影片
影象
cv2.imread(路徑)
cv2.imshow(視窗名稱，輸出物件）
cv2.waitkey(等待時間)
import cv2
img = cv2.imread("./Resources/lena.png")
cv2.imshow("Output", img)
cv2.waitKey(0)
影片
cap = cv2.VideoCapture("Resources/test_video.mp4")
while True:
    success, img = cap.read()
    cv2.imshow("Video", img)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
# 影片路徑
# 網路攝影機 0
# 預設解析度 1280x720
cap = cv2.VideoCapture(0)
cap.set(3, 640) # 寬度
cap.set(4, 480) # 高度
cap.set(10, 100) # 亮度
while True:
    success, img = cap.read()
    cv2.imshow("Video", img)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
# 影像大小調整-縮放
img = cv2.resize(img,(1000,500))
imgResize = cv2.resize(img, (300, 200))
imgResize = cv2.resize(img, (0,0), None, 0.5, 0.5)
# 旋轉 -1 水平 0 垂直 1 兩者
imgHor = cv2.flip(img,0)
imgVer = cv2.flip(img,1)
imgHorVer = cv2.flip(img,-1)
# 裁切-高度，寬度
imgCropped = img[0:200,200:500]
# 影片讀取
cap = cv2.VideoCapture("Resources/test_video.mp4")
# 影片儲存，mp4 -編碼格式 mp4v
fourcc = cv2.VideoWriter_fourcc(*'mp4v')
out = cv2.VideoWriter("output.mp4", fourcc, 20.0, (640,480))
while(cap.isOpened()):
    ret, frame = cap.read()
    if ret == True:
        out.write(frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
    else:
        break
cap.release()
out.release()
cv2.destroyAllWindows()
建立視窗
cv2.namedWindow("img", cv2.WINDOW_NORMAL)
# 讀取彩色影像
cv2.imread()
# 讀取灰階影像
cv2.imread(img, cv2.IMREAD_GRAYSCALE)
# 顯示影像
cv2.imshow("img", img)
# 等待按鍵
cv2.waitKey(0)
# 關閉視窗
cv2.destroyWindow("img")
# 關閉所有視窗
cv2.destroyAllWindows()
# 影像轉灰階
imgGray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
# 影像模糊
imgBlur = cv2.GaussianBlur(imgGray, (7, 7), 0)
# Canny 影像邊緣偵測
imgCanny = cv2.Canny(img, 150, 200)
imgDialation = cv2.dilate(imgCanny, kernel, iterations=1)
imgEroded = cv2.erode(imgDialation, kernel, iterations=1)
影像處理技術
影像處理的目的是什麼？從影像處理技術的三個層次來看看影像處理技術的應用以及影像處理的基礎知識吧！
https://www.ezonline.com.tw/blog/archives/2021/05/11/影像處理技術-影像處理的目的是什麼/
這是我們應該學習的課程
```

## 存取和修改像素值（2019-04-18）

首先載入一個彩色影像：

```python
>>> import cv2
>>> import numpy as np
>>> img = cv2.imread('messi5.jpg')
```

您可以透過行和列座標取得特定像素值。對於彩色BGR影像，每個像素值為包含藍色，綠色，紅色的陣列。對於灰階影像，每個像素值為對應的亮度。

```python
>>> px = img[100,100]
>>> print(px)
[157 166 200]
# accessing only blue pixel
>>> blue = img[100,100,0]
>>> print(blue)
157
```

您也可以修改像素值：

```python
>>> img[100,100] = [255,255,255]
>>> print img[100,100]
[255 255 255]
```

警告：
直接存取每個像素值並修改它會非常緩慢並不鼓勵。建議使用Numpy用於快速陣列計算。

## 影像加法：cv2.add / cv2.addWeighted（2019-04-18）

```cpp
dst = cv2.add(InputArray src1, InputArray src2, InputArray mask=noArray(), int dtype=-1)
```

- src1：輸入圖像或標量值。
- src2：輸入圖像或標量值。
- dst：輸出圖像。輸出圖像和輸入圖像有相同的尺寸和通道數。
- mask：可選的遮罩。8位元單通道圖像。指定要更改的元素。
- dtype：可選的輸出圖像深度。

```cpp
dst = cv2.addWeighted(InputArray src1, double alpha, InputArray src2, double beta, double gamma, int dtype=-1)
```

- src1：輸入圖像。
- alpha：src1的權重。
- src2：輸入圖像。和src1的尺寸和通道數相同。
- beta：src2的權重。
- gamma：每個圖像的縮放因子。
- dst：輸出圖像。輸出圖像和輸入圖像有相同的尺寸和通道數。
- dtype：可選的輸出圖像深度。

## 影像轉向（2018-12-27）

https://www.youtube.com/watch?v=At-Fb3QI1RY

## 讀寫圖檔與視窗（2018-09-19）

### 設定 JPEG

```python
# 設定 JPEG 圖片品質為 90（可用值為 0 ~ 100）
cv2.imwrite('output.jpg', img, [cv2.IMWRITE_JPEG_QUALITY, 90])

# 設定 PNG 壓縮層級為 5（可用值為 0 ~ 9）
cv2.imwrite('output.png', img, [cv2.IMWRITE_PNG_COMPRESSION, 5])
```

### 寫入不同圖檔格式

```python
cv2.imwrite('output.png', img)
cv2.imwrite('output.tiff', img)
```

### 寫入圖檔

```python
cv2.imwrite('output.jpg', img)
```

### 讓視窗可以自由縮放大小

```python
cv2.namedWindow('My Image', cv2.WINDOW_NORMAL)

cv2.imshow('My Image', img)
cv2.waitKey(0)
cv2.destroyAllWindows()
```

### 關閉 'My Image' 視窗

```python
cv2.destroyWindow('My Image')
```

### 按下任意鍵則關閉所有視窗

```python
cv2.waitKey(0)
cv2.destroyAllWindows()
```

### 顯示圖片

```python
cv2.imshow('My Image', img)
```

### cv2.IMREAD_UNCHANGED

讀取圖片中所有的 channels，包含透明度的 channel。

### cv2.IMREAD_GRAYSCALE

以灰階的格式來讀取圖片。

### cv2.IMREAD_COLOR

此為預設值，這種格式會讀取 RGB 三個 channels 的彩色圖片，而忽略透明度的 channel。

## 大筆電python openCV 驅動攝影機（2018-06-13，編輯 2019-10-27）

```python
import cv2
cam = cv2.VideoCapture(1)
success = True
while success:
    success, frame = cam.read()
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    cv2.imshow('frame', frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
cam.release()
cv2.destroyAllWindows()
```

## 大筆電python openCV USB攝影機（2018-06-13）

```python
import cv2

cam = cv2.VideoCapture(2)

success = True
while success:
    success,frame=cam.read()
    # Our operations on the frame come here
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # Display the resulting frame
    cv2.imshow('frame',frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# When everything done, release the capture
cam.release()
cv2.destroyAllWindows()
```

## 我的語法筆記（2018-06-20）

☐ 輸入import

## 結果

筆記示範的基礎操作包括：讀寫影像與影片、視窗建立與關閉、像素存取與修改、影像加法（`cv2.add`／`cv2.addWeighted`）、影像轉向、攝影機驅動與影片儲存；筆記未記錄量化的執行結果或效能數據。

## 小結

本筆記整理 OpenCV 讀寫影像、視窗、像素操作與攝影機驅動的基礎用法，程式碼見各則原文；進階的特徵偵測、雙目測距與機器學習見同目錄的 opencv-features.md、opencv-stereo-vision.md、opencv-machine-learning.md。

## 參考資料

- OpenCV（維基百科）：https://zh.wikipedia.org/wiki/OpenCV
- 影像處理技術——影像處理的目的是什麼？：https://www.ezonline.com.tw/blog/archives/2021/05/11/影像處理技術-影像處理的目的是什麼/
- 影像轉向（YouTube）：https://www.youtube.com/watch?v=At-Fb3QI1RY

## 研究流程圖、思維圖、時間表

```mermaid
flowchart TD
    A["讀取影像或影片"] --> B["影像處理與預處理"]
    B --> C["去雜訊與影像強化"]
    C --> D["二值化凸顯形狀特徵"]
    D --> E["電腦視覺與特徵擷取"]
    E --> F["邊緣、圓形、角點偵測"]
    F --> G["AI 深度學習與影像辨識"]
    G --> H["CNN 擷取特徵訓練模型"]
    H --> I["機器感知與辨識"]
```

```mermaid
mindmap
  root((OpenCV 基礎))
    影像處理
      去雜訊
      影像強化
      二值化
    電腦視覺
      邊緣偵測
      圓形偵測
      角點偵測
    深度學習
      CNN
      TensorFlow
      Keras
    基本操作
      讀寫影像
      視窗顯示
      像素操作
      影片讀取與儲存
      攝影機驅動
    影像處理函式
      轉灰階
      高斯模糊
      Canny
      膨脹與侵蝕
```

```mermaid
timeline
    title OpenCV 基礎
    section 2018 年
      2018-06-13 : 大筆電 OpenCV 驅動攝影機
      2018-06-20 : 語法筆記
      2018-09-19 : 讀寫圖檔與視窗
      2018-12-27 : 影像轉向
    section 2019 年
      2019-04-18 : 像素存取與影像加法
    section 2020 年
      2020-05-15 : 影像處理的三個層次
      2020-05-24 : OpenCV 介紹
      2020-12-21 : 追蹤影像常用
    section 2024 年
      2024-03-07 : 影像處理層次筆記編輯
```
