# OpenCV 雙目視覺：測距、標定、深度圖

## 摘要

本筆記收錄 2018–2022 年的 10 則 OpenCV 雙目視覺筆記（Google Keep 搬遷，標籤 LV.2 [OpenCV]）：雙攝影頭同時拍照、相機標定與標定數據應用、立體更正（`stereoRectify`）、StereoBM 深度圖轉換，以及單相機相似三角形測距。

## 關鍵字

雙目視覺、相機標定、stereoRectify、StereoBM、視差圖、深度圖、相似三角形測距

## 背景

本筆記為 Google Keep 搬遷的 OpenCV 雙目視覺筆記（2018–2022，標籤 LV.2 [OpenCV]）。課題是「兩隻眼睛判斷距離」：雙攝影頭取像、標定取得相機內外參數，再由視差算深度；單相機則以相似三角形由已知物體寬度與像素寬度推算距離（見「課題」與「獲得相機到物體或者目標的距離」兩則）。

## 雙攝影測距（2019-06-05）

https://blog.csdn.net/hunzhangzui9837/article/details/82858935

## 雙目拍照（2020-03-06）

```python
#!/usr/bin/python
# -*- coding: utf-8 -*-
import cv2
import time
AUTO = True  # 自動拍照，手動s键拍照
INTERVAL = 2 # 自動拍照間隔
cv2.namedWindow("left")
cv2.namedWindow("right")
cv2.moveWindow("left", 0, 0)
cv2.moveWindow("right", 640, 0)
left_camera = cv2.VideoCapture(0)
#cv2.waitKey(50)
#left_camera.set(cv2.CV_CAP_PROP_FRAME_WIDTH,320)
#left_camera.set(cv2.CV_CAP_PROP_FRAME_HEIGHT,240)
right_camera = cv2.VideoCapture(3)
#right_camera.set(cv2.CV_CAP_PROP_FRAME_WIDTH,320)
#right_camera.set(cv2.CV_CAP_PROP_FRAME_HEIGHT,240)
counter = 0
utc = time.time()
pattern = (12, 8) # 棋盤格尺寸
folder = "./snapshot/" # 拍照文件目錄
def shot(pos, frame):
    global counter
    path = folder + pos + "_" + str(counter) + ".jpg"
    cv2.imwrite(path, frame)
    print("snapshot saved into: " + path)
while True:
    ret, left_frame = left_camera.read()
    ret, right_frame = right_camera.read()
    cv2.imshow("left", left_frame)
    cv2.imshow("right", right_frame)
    now = time.time()
    if AUTO and now - utc >= INTERVAL:
        shot("left", left_frame)
        shot("right", right_frame)
        counter += 1
        utc = now
    key = cv2.waitKey(1)
    if key == ord("q"):
        break
    elif key == ord("s"):
        shot("left", left_frame)
        shot("right", right_frame)
        counter += 1
left_camera.release()
right_camera.release()
cv2.destroyWindow("left")
cv2.destroyWindow("right")
```

## 同時兩個攝影頭攝取照片（編輯 2022-01-14）

```python
# -*- coding: utf-8 -*-
"""
Created on Thu Oct  4 13:05:50 2018
@author: DR
"""
#!/usr/bin/python
# -*- coding: utf-8 -*-
import cv2
import time
AUTO = True  # 自動拍照，或者手動s键拍照
INTERVAL = 2 # 自动拍照间隔
cv2.namedWindow("left")
cv2.namedWindow("right")
cv2.moveWindow("left", 0, 0)
cv2.moveWindow("right", 400, 0)
left_camera = cv2.VideoCapture(0)
#cv2.waitKey(50)
#left_camera.set(cv2.CV_CAP_PROP_FRAME_WIDTH,320)
#left_camera.set(cv2.CV_CAP_PROP_FRAME_HEIGHT,240)
right_camera = cv2.VideoCapture(3)
#right_camera.set(cv2.CV_CAP_PROP_FRAME_WIDTH,320)
#right_camera.set(cv2.CV_CAP_PROP_FRAME_HEIGHT,240)
counter = 0
utc = time.time()
pattern = (12, 8) # 棋盘格尺寸
folder = "./snapshot/" # 拍照文件目录
def shot(pos, frame):
    global counter
    path = folder + pos + "_" + str(counter) + ".jpg"
    cv2.imwrite(path, frame)
    print("snapshot saved into: " + path)
while True:
    ret, left_frame = left_camera.read()
    ret, right_frame = right_camera.read()
    cv2.imshow("left", left_frame)
    cv2.imshow("right", right_frame)
    now = time.time()
    if AUTO and now - utc >= INTERVAL:
        shot("left", left_frame)
        shot("right", right_frame)
        counter += 1
        utc = now
    key = cv2.waitKey(1)
    if key == ord("q"):
        break
    elif key == ord("s"):
        shot("left", left_frame)
        shot("right", right_frame)
        counter += 1
left_camera.release()
right_camera.release()
cv2.destroyWindow("left")
cv2.destroyWindow("right")
```

## 應用標定數據（2018-09-26）

```python
# filename: camera_configs.py
import cv2
import numpy as np

left_camera_matrix = np.array([[824.93564, 0., 251.64723],
                               [0., 825.93598, 286.58058],
                               [0., 0., 1.]])
left_distortion = np.array([[0.23233, -0.99375, 0.00160, 0.00145, 0.00000]])

right_camera_matrix = np.array([[853.66485, 0., 217.00856],
                                [0., 852.95574, 269.37140],
                                [0., 0., 1.]])
right_distortion = np.array([[0.30829, -1.61541, 0.01495, -0.00758, 0.00000]])

om = np.array([0.01911, 0.03125, -0.00960]) # 旋转关系向量
R = cv2.Rodrigues(om)[0]  # 使用Rodrigues变换将om变换为R
T = np.array([-70.59612, -2.60704, 18.87635]) # 平移关系向量

size = (640, 480) # 圖像尺寸

# 立體更正
R1, R2, P1, P2, Q, validPixROI1, validPixROI2 = cv2.stereoRectify(left_camera_matrix, left_distortion,right_camera_matrix, right_distortion, size, R,T)
# 計算更正map
left_map1, left_map2 = cv2.initUndistortRectifyMap(left_camera_matrix, left_distortion, R1, P1, size, cv2.CV_16SC2)
right_map1, right_map2 = cv2.initUndistortRectifyMap(right_camera_matrix, right_distortion, R2, P2, size, cv2.CV_16SC2)
```

## 轉換深度圖（2018-12-14）

```python
import numpy as np
import cv2
import camera_configs

cv2.namedWindow("left")
cv2.namedWindow("right")
cv2.namedWindow("depth")
cv2.moveWindow("left", 0, 0)
cv2.moveWindow("right", 600, 0)
cv2.createTrackbar("num", "depth", 0, 10, lambda x: None)
cv2.createTrackbar("blockSize", "depth", 5, 255, lambda x: None)
camera1 = cv2.VideoCapture(0)
camera2 = cv2.VideoCapture(1)

# 設定按鍵事件，顯示目前距離
def callbackFunc(e, x, y, f, p):
    if e == cv2.EVENT_LBUTTONDOWN:
        print threeD[y][x]

cv2.setMouseCallback("depth", callbackFunc, None)

while True:
    ret1, frame1 = camera1.read()
    ret2, frame2 = camera2.read()

    if not ret1 or not ret2:
        break

    # 根据更正map对图片进行重构
    img1_rectified = cv2.remap(frame1, camera_configs.left_map1, camera_configs.left_map2, cv2.INTER_LINEAR)
    img2_rectified = cv2.remap(frame2, camera_configs.right_map1, camera_configs.right_map2, cv2.INTER_LINEAR)

    # 将图片置为灰度图，为StereoBM作准备
    imgL = cv2.cvtColor(img1_rectified, cv2.COLOR_BGR2GRAY)
    imgR = cv2.cvtColor(img2_rectified, cv2.COLOR_BGR2GRAY)

    # 两个trackbar用来调节不同的参数查看效果
    num = cv2.getTrackbarPos("num", "depth")
    blockSize = cv2.getTrackbarPos("blockSize", "depth")
    if blockSize % 2 == 0:
        blockSize += 1
    if blockSize < 5:
        blockSize = 5

    # 根据Block Maching方法生成差异图（opencv里也提供了SGBM/Semi-Global Block Matching算法，有兴趣可以试试）
    stereo = cv2.StereoBM_create(numDisparities=16*num, blockSize=blockSize)
    disparity = stereo.compute(imgL, imgR)

    disp = cv2.normalize(disparity, disparity, alpha=0, beta=255, norm_type=cv2.NORM_MINMAX, dtype=cv2.CV_8U)
    # 将图片扩展至3d空间中，其z方向的值则为当前的距离
    threeD = cv2.reprojectImageTo3D(disparity.astype(np.float32)/16., camera_configs.Q)

    cv2.imshow("left", img1_rectified)
    cv2.imshow("right", img2_rectified)
    cv2.imshow("depth", disp)

    key = cv2.waitKey(1)
    if key == ord("q"):
        break
    elif key == ord("s"):
        cv2.imwrite("./snapshot/BM_left.jpg", imgL)
        cv2.imwrite("./snapshot/BM_right.jpg", imgR)
        cv2.imwrite("./snapshot/BM_depth.jpg", disp)

camera1.release()
camera2.release()
cv2.destroyAllWindows()
```

## 獲得相機到物體或者目標的距離（2018-09-20，編輯 2018-11-19）

☐ 用相似三角形計算物體或者目標到相機的距離
☐ 我們將使用相似三角形來計算 相機到一個已知的物體或者目標的距離。
☐ 寬度為 W 的目標或者物體。然後我們將這個目標放在距離我們的相機為 D 的位置。我們用相機對物體進行拍照並且測量物體的像素寬度 P 。這樣我們就得出了相機焦距的公式：
☐ F = (P x D) / W
☐ 離相機距離 D = 24 英寸的地方放一張標準的 8.5 x 11 英寸的 A4 紙（橫着放；W = 11）並且拍下一張照片。我測量出照片中 A4 紙的像素寬度為 P = 249 像素。
☐ 因此我的焦距 F 是：
☐ F = (248px x 24in) / 11in = 543.45
☐ 相機移動靠近或者離遠物體或者目標時，用相似三角形來計算出物體離相機的距離：
☐ D’ = (W x F) / P
☐ 假設我將相機移到距離目標 3 英尺的地方並且拍下上述的 A4 紙。通過自動的圖形處理我可以獲得圖片中 A4 紙的像素距離為 170 像素。將這個代入公式得：
☐ 約 36 英寸，合 3 英尺。
☐ D’ = (11in x 543.45) / 170 = 35 英寸

## MATLAB測量（2018-10-04）

（無文字內容；原筆記附一張 MATLAB 相機標定工具的桌面截圖，畫面中有棋盤格影像與偵測結果視窗）

## 雙眼測距離（2018-10-08）

☐ 雙眼測距離
☐ 輸入兩眼距離
☐ 把讀出的校正數據輸入openCV

## 攝影機（2018-09-26）

☐ 單一校正
☐ 安裝meTleb
☐ 套用攝影

## 課題（2018-09-14）

☐ 兩隻眼睛判斷距離 Python opCV
☐ 網路找範例

## 結果

標定數據記錄於「應用標定數據」一則（`camera_configs.py`）：左右相機內參矩陣、畸變係數、旋轉關係向量 om 與平移關係向量 T，圖像尺寸 640×480。相似三角形測距一則以 A4 紙（W = 11 英寸）實測：D = 24 英寸處像素寬度 P = 249 像素，得焦距 F = 543.45；相機移至 3 英尺處量得 170 像素，算得距離 D' = 35 英寸（該則內文數字前後寫法略有出入：像素寬度寫 249 又寫 248，距離寫約 36 英寸又寫 35 英寸，原文如此）。

## 小結

本筆記整理雙目拍照、相機標定、立體更正到 StereoBM 深度圖的完整流程，以及相似三角形單相機測距的實測算例，程式碼見各則原文；深度圖可點選顯示該點距離（見「轉換深度圖」一則）。

## 參考資料

- 雙攝影測距（CSDN）：https://blog.csdn.net/hunzhangzui9837/article/details/82858935

## 研究流程圖、思維圖、時間表

```mermaid
flowchart TD
    A["雙攝影頭同時取像"] --> B["拍攝棋盤格標定照片"]
    B --> C["相機標定取得內外參數"]
    C --> D["立體更正 stereoRectify"]
    D --> E["生成更正 map"]
    E --> F["remap 重構左右影像"]
    F --> G["StereoBM 計算視差圖"]
    G --> H["reprojectImageTo3D 轉深度"]
    H --> I["點選深度圖顯示距離"]
    A --> J["單相機相似三角形測距"]
    J --> K["焦距 F 等於 P 乘 D 除以 W"]
```

```mermaid
mindmap
  root((OpenCV 雙目視覺))
    雙目拍照
      左右攝影頭
      自動或手動拍攝
      棋盤格 12x8
    相機標定
      內參矩陣
      畸變係數
      旋轉與平移
    立體更正
      stereoRectify
      initUndistortRectifyMap
      remap
    深度圖
      StereoBM
      視差圖
      三維重投影
    測距
      相似三角形
      焦距公式
      雙眼測距
```

```mermaid
timeline
    title OpenCV 雙目視覺
    section 2018 年
      2018-09-14 : 課題：兩隻眼睛判斷距離
      2018-09-20 : 相似三角形測距
      2018-09-26 : 標定數據與攝影機
      2018-10-04 : MATLAB 測量
      2018-10-08 : 雙眼測距離
      2018-12-14 : 轉換深度圖
    section 2019 年
      2019-06-05 : 雙攝影測距
    section 2020 年
      2020-03-06 : 雙目拍照
    section 2022 年
      2022-01-14 : 雙攝影頭筆記編輯
```
