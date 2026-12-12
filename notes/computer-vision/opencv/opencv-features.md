# OpenCV 特徵偵測：角點、人臉、圓環、追蹤、blob

## 摘要

本筆記收錄 2018–2024 年的 9 則 OpenCV 特徵偵測學習筆記（Google Keep 搬遷，標籤 LV.2 [OpenCV]）：Harris 角點偵測、Haar 人臉與眼睛偵測、Hough 圓環偵測、meanShift／CamShift 追蹤、SimpleBlobDetector、侵蝕與膨脹、Canny 邊緣與常見的五大模糊。

## 關鍵字

Harris 角點、Haar 分類器、Hough 圓環、Mean Shift、CamShift、SimpleBlobDetector、Canny、侵蝕、膨脹

## 背景

本筆記為 Google Keep 搬遷的 OpenCV 特徵偵測筆記（2018–2024，標籤 LV.2 [OpenCV]）。特徵偵測屬於影像處理的中階層次：在有效的影像來源基礎上擷取邊緣、圓形、角點等特徵關鍵，再交由分類器判斷（見 opencv-basics.md「影像處理領域的三個層次」一則）。

## 侵蝕與膨脹（2019-06-11）

https://blog.csdn.net/wangxuwen2/article/details/51895264

## 求导中使用的窗口大小（2019-04-28）

```python
# -*-coding:utf8-*-
__author__ = 'play4fun'
"""
create time:15-10-28 下午7:27

cv2.cornerHarris() 参数如下
• img - 数据类型为 float32 的 输入图像。
• blockSize - 点检测中考虑的邻域大小。
• ksize - Sobel 求导中使用的窗口大小
• k - Harris 点检测方程中的自由参数，取值参数为 [0.04, 0.06].
"""

import cv2
import numpy as np

# filename = 'chessboard.png'
filename = 'sudoku.jpg'
# filename = '../data/chessboard-3.png'
# filename = '../data/corner-detection.jpg'

img = cv2.imread(filename)
img = cv2.resize(img, (640, 480))
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
gray = np.float32(gray)

# 输入图像必须是 float32 最后一个参数在 0.04 到 0.05 之间
dst = cv2.cornerHarris(gray, 2, 3, 0.04)
# result is dilated for marking the corners, not important
dst = cv2.dilate(dst, None)
# Threshold for an optimal value, it may vary depending on the image.
img[dst > 0.01 * dst.max()] = [0, 0, 255]

cv2.namedWindow('dst', cv2.WINDOW_NORMAL)
cv2.imshow('dst', img)
cv2.waitKey(0)
cv2.destroyAllWindows()
```

## 以 Haar 特征分类器为基础的面部检测技术（2019-05-09）

```python
# -*- coding: utf-8 -*-
'''
以 Haar 特征分类器为基础的面部检测技术
将面部检测扩展到眼部检测等。

以 Haar 特征分类器为基础的对象检测技术是一种非常有效的对象检测技术，2001 年 Paul_Viola 和 Michael_Jones 提出。它是基于机器学习的，使用大量的正样本图像训练得到一个 cascade_function，最后再用它来做对象检测。
现在我们来学习人脸检测。开始时，算法需要大量的正样本图像（人脸图像）和负样本图像（不含人脸的图像）来训练分类器。我们需要从其中提取特征。下图中的 Haar 特征会被使用。它们就像我们的卷积核。每一个特征是一个值，这个值等于黑色矩形中的像素值之和减去白色矩形中的像素值之和。

那么我们怎样从超过 160000+ 个特征中选出最好的特征呢？
使用 Adaboost。

OpenCV 自带了训练器和检测器。如果你想自己训练一个分类器来检测汽车、飞机等，可以使用 OpenCV 构建。
Cascade Classifier Training: http://docs.opencv.org/2.4/doc/user_guide/ug_traincascade.html
'''
import numpy as np
import cv2
# 运行之前，检查cascade文件路径是否在你的电脑上
face_cascade = cv2.CascadeClassifier('haarcascade_frontalface_default.xml')
eye_cascade = cv2.CascadeClassifier('haarcascade_eye.xml')
# img = cv2.imread('../data/sachin.jpg')
# img = cv2.imread('../data/kongjie_hezhao.jpg')
img = cv2.imread('airline-stewardess-bikini.jpg')
#img = cv2.imread('girls.jpeg')
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
# cv2.imshow('gray', gray)
# Detects objects of different sizes in the input image.
# The detected objects are returned as a list of rectangles.
# cv2.CascadeClassifier.detectMultiScale(image, scaleFactor, minNeighbors, flags, minSize, maxSize)
# scaleFactor – Parameter specifying how much the image size is reduced at each image
# scale.
# minNeighbors – Parameter specifying how many neighbors each candidate rectangle should
# have to retain it.
# minSize – Minimum possible object size. Objects smaller than that are ignored.
# maxSize – Maximum possible object size. Objects larger than that are ignored.
# faces = face_cascade.detectMultiScale(gray, 1.3, 5)
faces = face_cascade.detectMultiScale(gray)#, scaleFactor=1.2, minNeighbors=5, minSize=(30, 30), flags=cv2.CASCADE_SCALE_IMAGE)#改进
print("Detected ", len(faces), " face")
for (x, y, w, h) in faces:
    img = cv2.rectangle(img, (x, y), (x + w, y + h), (255, 0, 0), 2)
    roi_gray = gray[y:y + h, x:x + w]
    roi_color = img[y:y + h, x:x + w]
    eyes = eye_cascade.detectMultiScale(roi_gray)
    for (ex, ey, ew, eh) in eyes:
        cv2.rectangle(roi_color, (ex, ey), (ex + ew, ey + eh), (0, 255, 0), 2)
cv2.imshow('img', img)
cv2.waitKey(0)
cv2.destroyAllWindows()
```

## 均值漂移(meanShift、CamShift)（2019-05-04）

均值漂移主要用在視覺跟蹤，作法為從反投影直方圖的概率圖，得到目標影像出現在原始影像各個位置的概率，假設我們已知物體的大概位置，從這最初的位置，迭代移動來得到最大概率的位置，就是目標影像的精確位置，所以一開始的大概位置會影響到計算結果和花費時間。

OpenCV提供meanShift()函式處理均值漂移，計算預定窗口的加權平均值，將窗口中心移動到數據點的重心處，並重複這個過程來鎖定局部最大值，直到窗口重心收斂到一個穩定點，meanShift()函式定義了兩種終止條件，分別是迭代次數以及窗口中心的位移量，這個終止條件保存在TermCriteria中。

OpenCV另外有CamShift算法，這是一個改良的均值漂移算法，會調整搜尋窗口的尺寸和方向角度。

OpenCV均值漂移

```cpp
int meanShift(InputArray probImage, Rect& window, TermCriteria criteria)
```

probImage：輸入反投影圖。
window：一開始的搜尋窗口。
criteria：停止條件。
window最後變更為搜尋結果的位置，函式返回迭代次數。

```cpp
TermCriteria(int type, int maxCount, double epsilon) //TermCriteria類別的建構式
```

type：停止型態，COUNT、EPS或COUNT + EPS。
maxCount：迭代次數的最大值。
epsilon：停止條件，迭代在多少的準確度下停止。

OpenCV均值漂移

```cpp
RotatedRect CamShift(InputArray probImage, Rect& window, TermCriteria criteria)
```

probImage：輸入反投影圖。
window：一開始的搜尋窗口。
criteria：停止條件。
函式返回搜尋結果的旋轉矩形。

## Hough 圓環偵測（編輯 2023-03-17）

```python
# -*-coding:utf8-*-
# __author__ = 'play4fun'
"""
create time:15-10-25 下午12:02
一個圓環 需要 3 個參數來確定。所以進行圓環霍夫變換的累加器必須是 3 維的 這樣的效率就會很低。所以 OpenCV 用了一个比较巧妙的办法——霍夫梯度法，它可以使用邊界的梯度信息。

參數：
image： 8位，單通道圖像。如果使用彩色圖像，請先轉換為灰度。
method：定義檢測圖像中的圓的方法。目前，唯一實現的方法是cv2.HOUGH_GRADIENT對應於Yuen等人的論文。
dp：該參數是累加器分辨率與圖像分辨率的反比（詳見Yuen等人）。實質上，dp獲取越大，累加器數組越小。
minDist：檢測到的圓的中心（x，y）坐標之間的最小距離。如果minDist太小，則可能（錯誤地）檢測到與原始相鄰的多個圓。如果minDist太大，那麼一些圈子根本就不會被檢測到。
param1： Yuen等人用於處理邊緣檢測的梯度值方法。
param2：該cv2.HOUGH_GRADIENT方法的累加器閾值。閾值越小，檢測到的圈子越多（包括虛假圈子）。閾值越大，可能會返回的圈數越多。
minRadius：半徑的最小大小（以像素為單位）。
maxRadius：半徑的最大大小（以像素為單位）。
"""
import cv2
import numpy as np
img = cv2.imread('OpenCV_Logo_with_text.png', 0)
if img is None:
    print("read image fail")
    exit()
else:
    print(img.shape)
img = cv2.medianBlur(img, 5)
cimg = cv2.cvtColor(img, cv2.COLOR_GRAY2BGR)
#HoughCircles(image, method, dp, minDist, circles=None, param1=None, param2=None, minRadius=None, maxRadius=None)
circles = cv2.HoughCircles(img, cv2.HOUGH_GRADIENT, 1, 20, param1=50, param2=30, minRadius=0, maxRadius=0)
circles = np.uint16(np.around(circles))
print(circles)
for i in circles[0, :]:
    # draw the outer circle
    cv2.circle(cimg, (i[0], i[1]), i[2], (0, 255, 0), 2)
    # draw the center of the circle
    cv2.circle(cimg, (i[0], i[1]), 2, (0, 0, 255), 3)
cv2.imshow('detected circles', cimg)
cv2.waitKey(0)
cv2.destroyAllWindows()
# Python: cv2.HoughCircles(image, method, dp, minDist, circles, param1, param2, minRadius, maxRadius)
# Parameters:
# image – 8-bit, single-channel, grayscale input image.
# 返回结果为 Output vector of found circles. Each vector is encoded as a
# 3-element floating-point vector (x, y, radius) .
# circle_storage – In C function this is a memory storage that will contain
# the output sequence of found circles.
# method – Detection method to use. Currently, the only implemented method is
# CV_HOUGH_GRADIENT , which is basically 21HT , described in [Yuen90].
# dp – Inverse ratio of the accumulator resolution to the image resolution.
# For example, if dp=1 , the accumulator has the same resolution as the input image.
# If dp=2 , the accumulator has half as big width and height.
# minDist – Minimum distance between the centers of the detected circles.
# If the parameter is too small, multiple neighbor circles may be falsely
# detected in addition to a true one. If it is too large, some circles may be missed.
# param1 – First method-specific parameter. In case of CV_HOUGH_GRADIENT ,
# it is the higher threshold of the two passed to the Canny() edge detector
# (the lower one is twice smaller).
# param2 – Second method-specific parameter. In case of CV_HOUGH_GRADIENT ,
# it is the accumulator threshold for the circle centers at the detection stage.
# The smaller it is, the more false circles may be detected. Circles,
# corresponding to the larger accumulator values, will be returned first.
# minRadius – Minimum circle radius.
# maxRadius – Maximum circle radius.
```

## 偵測顏色圓形物體（2019-05-02）

```python
#https://www.learnopencv.com/blob-detection-using-opencv-python-c/
import cv2
import numpy as np;
# 讀取圖像
im = cv2.imread("300px-Reactive_lymph.jpg", cv2.IMREAD_GRAYSCALE)
# 導入簡單的檢測器參數
params = cv2.SimpleBlobDetector_Params()
# 更改閾值
params.minThreshold = 150
params.maxThreshold = 200
# 按顏色過濾。
filterByColor = True;
blobColor = 2;
# 按區域過濾。
params.filterByArea = True
params.minArea = 150
#按圓度過濾
params.filterByCircularity = True
params.minCircularity = 0.1
# Contraxity過濾
params.filterByConvexity = True
params.minConvexity = 0.87
# Inertia過濾
params.filterByInertia = True
params.minInertiaRatio = 0.01
# 使用參數創建檢測器
ver = (cv2.__version__).split('.')
if int(ver[0]) < 3 :
	detector = cv2.SimpleBlobDetector(params)
else :
	detector = cv2.SimpleBlobDetector_create(params)
# 檢測blob
keypoints = detector.detect(im)
# 將檢測到的blob繪製為紅色圓圈。
# cv2.DRAW_MATCHES_FLAGS_DRAW_RICH_KEYPOINTS ensures
# 圓的大小對應blob的大小
im_with_keypoints = cv2.drawKeypoints(im, keypoints, np.array([]), (0,0,255), cv2.DRAW_MATCHES_FLAGS_DRAW_RICH_KEYPOINTS)
# 顯示blob
cv2.imshow("Keypoints", im_with_keypoints)
cv2.waitKey(0)
```

## 使用顏色、大小、形狀來過濾候選blob（2019-04-25）

```python
#https://www.learnopencv.com/blob-detection-using-opencv-python-c/
import cv2
import numpy as np;
# 讀取圖像
im = cv2.imread("blob.jpg", cv2.IMREAD_GRAYSCALE)
# 導入簡單的檢測器參數
params = cv2.SimpleBlobDetector_Params()
# 更改閾值
params.minThreshold = 150
params.maxThreshold = 255
# 按顏色過濾。
# filterByColor = True;
# blobColor = 0;
# 按區域過濾。
params.filterByArea = True
params.minArea = 1500
#按圓度過濾
params.filterByCircularity = True
params.minCircularity = 0.1
# Contraxity過濾
params.filterByConvexity = True
params.minConvexity = 0.87
# Inertia過濾
params.filterByInertia = True
params.minInertiaRatio = 0.01
# 使用參數創建檢測器
ver = (cv2.__version__).split('.')
if int(ver[0]) < 3 :
	detector = cv2.SimpleBlobDetector(params)
else :
	detector = cv2.SimpleBlobDetector_create(params)
# 檢測blob
keypoints = detector.detect(im)
# 將檢測到的blob繪製為紅色圓圈。
# cv2.DRAW_MATCHES_FLAGS_DRAW_RICH_KEYPOINTS ensures
# 圓的大小對應blob的大小
im_with_keypoints = cv2.drawKeypoints(im, keypoints, np.array([]), (0,0,255), cv2.DRAW_MATCHES_FLAGS_DRAW_RICH_KEYPOINTS)
# 顯示blob
cv2.imshow("Keypoints", im_with_keypoints)
cv2.waitKey(0)
```

## 常見的五大模糊（2018-11-12，編輯 2024-04-01）

☐ 運動模糊
☐ 散焦模糊
☐ 高斯模糊
☐ 噪音干擾
☐ 變形，曲面，光照明

## Canny 視窗（2018-06-20）

☐ cv.imshow("Canny",dst)  新增一個叫Canny的外掛程式

## 結果

各方法程式的顯示結果記錄於各則原文：Harris 角點以紅色標記、Haar 人臉以藍框、眼睛以綠框標出、Hough 圓環畫綠色外圈與紅色圓心、SimpleBlobDetector 以紅色圓圈標出 blob。筆記未記錄量化的偵測準確率。

## 小結

本筆記整理 Harris 角點、Haar 人臉、Hough 圓環、Mean Shift／CamShift 追蹤與 blob 偵測等傳統特徵方法的程式碼與參數說明，完整程式碼見各則原文；雙目測距與機器學習見同目錄的 opencv-stereo-vision.md、opencv-machine-learning.md。

## 參考資料

- 侵蝕與膨脹（CSDN）：https://blog.csdn.net/wangxuwen2/article/details/51895264
- Blob Detection Using OpenCV (Python, C++)（LearnOpenCV）：https://www.learnopencv.com/blob-detection-using-opencv-python-c/（見「偵測顏色圓形物體」與「使用顏色、大小、形狀來過濾候選blob」兩則）
- Hough 圓環一則引用的 Yuen 等人方法，見該則程式註解（[Yuen90]）

## 研究流程圖、思維圖、時間表

```mermaid
flowchart TD
    A["讀取影像"] --> B["轉灰階"]
    B --> C{"選擇偵測方法"}
    C --> D["Harris 角點偵測"]
    C --> E["Haar 人臉與眼睛偵測"]
    C --> F["Hough 圓環偵測"]
    C --> G["SimpleBlobDetector"]
    C --> H["Mean Shift 與 CamShift 追蹤"]
    D --> I["標記結果並顯示"]
    E --> I
    F --> I
    G --> I
    H --> I
```

```mermaid
mindmap
  root((OpenCV 特徵偵測))
    角點偵測
      Harris
      Sobel 視窗
    人臉偵測
      Haar 分類器
      眼睛偵測
      Adaboost
    圓環偵測
      Hough 梯度法
      圓心與半徑
    Blob 偵測
      顏色過濾
      面積過濾
      圓度與凸度
    追蹤
      Mean Shift
      CamShift
      反投影直方圖
    影像品質
      五大模糊
      Canny 邊緣
```

```mermaid
timeline
    title OpenCV 特徵偵測
    section 2018 年
      2018-06-20 : Canny 視窗
      2018-11-12 : 常見的五大模糊
    section 2019 年
      2019-04-25 : 顏色、大小、形狀過濾 blob
      2019-04-28 : Harris 角點偵測
      2019-05-02 : 偵測顏色圓形物體
      2019-05-04 : Mean Shift 與 CamShift
      2019-05-09 : Haar 人臉偵測
      2019-06-11 : 侵蝕與膨脹
    section 2023 年
      2023-03-17 : Hough 圓環偵測編輯
    section 2024 年
      2024-04-01 : 五大模糊編輯
```
