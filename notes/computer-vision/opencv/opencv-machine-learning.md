# OpenCV 機器學習：SVM 手寫辨識、人臉辨識、CNN

## 摘要

本筆記收錄 2018–2020 年的 5 則 OpenCV 機器學習筆記（Google Keep 搬遷，標籤 LV.2 [OpenCV]）：以 SVM 實作手寫數字辨識（`digits.png`、deskew 矯正、HOG 特徵、線性核 C=2.67、gamma=5.383）、Eigenface／Fisherface 人臉辨識，以及卷積神經網絡（CNN）的概念說明。

## 關鍵字

SVM、手寫辨識、HOG、deskew、Eigenface、Fisherface、CNN、digits.png

## 背景

本筆記為 Google Keep 搬遷的 OpenCV 機器學習筆記（2018–2020，標籤 LV.2 [OpenCV]）。在影像處理與特徵擷取之後，機器學習把影像特徵交給分類器做辨識：SVM 以 HOG 特徵辨識手寫數字，CNN 則讓演算法自己擷取影像特徵進行模型訓練（見 opencv-basics.md「影像處理領域的三個層次」一則與本檔「卷積神經網絡」一則）。

## SVM 手寫辨識（註解版，2019-05-09）

```python
import cv2
import numpy as np

SZ=20
bin_n = 16 # Number of bins

##svm_params = dict( kernel_type = cv2.SVM_LINEAR,
##          svm_type = cv2.SVM_C_SVC,
##          C=2.67, gamma=5.383 )

affine_flags = cv2.WARP_INVERSE_MAP|cv2.INTER_LINEAR

def deskew(img):
    m = cv2.moments(img)
    if abs(m['mu02']) < 1e-2:
        return img.copy()
    skew = m['mu11']/m['mu02']
    M = np.float32([[1, skew, -0.5*SZ*skew], [0, 1, 0]])
    img = cv2.warpAffine(img,M,(SZ, SZ),flags=affine_flags)
    return img

def hog(img):
    gx = cv2.Sobel(img, cv2.CV_32F, 1, 0)
    gy = cv2.Sobel(img, cv2.CV_32F, 0, 1)
    mag, ang = cv2.cartToPolar(gx, gy)
    bins = np.int32(bin_n*ang/(2*np.pi))  # quantizing binvalues in (0...16)
    bin_cells = bins[:10,:10], bins[10:,:10], bins[:10,10:], bins[10:,10:]
    mag_cells = mag[:10,:10], mag[10:,:10], mag[:10,10:], mag[10:,10:]
    hists = [np.bincount(b.ravel(), m.ravel(), bin_n) for b, m in zip(bin_cells, mag_cells)]
    hist = np.hstack(hists) # hist is a 64 vector
    eps = 1e-7
    hist /= hist.sum() + eps
    hist = np.sqrt(hist)
    hist /= np.linalg.norm(hist) + eps
    return hist

img = cv2.imread('digits.png',0)

cells = [np.hsplit(row,100) for row in np.vsplit(img,50)]

# First half is trainData, remaining is testData
train_cells = [ i[:50] for i in cells ]
test_cells = [ i[50:] for i in cells]

######   Now training   ########################
# map()是Python 內置的高階函數，它接收一個函數f() 和一個list，並通過把函數f 依次作用在 list 的每個元素上，得到一個新的 list 並返回。

deskewed = [list(map(deskew,row)) for row in train_cells]
hogdata = [list(map(hog,row)) for row in deskewed]
trainData = np.float32(hogdata).reshape(-1,64)
responses = np.repeat(np.arange(10),250)[:,np.newaxis]

##svm = cv2.SVM()
##svm.train(trainData,responses, params=svm_params)
##svm.save('svm_data.dat')

svm = cv2.ml.SVM_create()
svm.setKernel(cv2.ml.SVM_LINEAR)
svm.setType(cv2.ml.SVM_C_SVC)
svm.setC(2.67)
svm.setGamma(5.383)
svm.train(trainData, cv2.ml.ROW_SAMPLE, responses)
svm.save('svm_data.dat')

######   Now testing  ########################
deskewed = [list(map(deskew,row)) for row in test_cells]
hogdata = [list(map(hog,row)) for row in deskewed]
testData = np.float32(hogdata).reshape(-1,64)
result = svm.predict(testData)

#######   Check Accuracy   ########################
mask = result[1]==responses
correct = np.count_nonzero(mask)
print(correct*100.0/result[1].size)
print (correct*100.0/result.size)
```

## 手寫辨識（2018-11-13）

```python
import cv2
import numpy as np
from matplotlib import pyplot as plt
#from sklearn import svm, datasets
SZ=20
bin_n = 16 # Number of bins

svm_params = dict( kernel_type = cv2.ml.SVM_LINEAR,
     svm_type = cv2.ml.SVM_C_SVC,
     C=2.67, gamma=5.383 )

affine_flags = cv2.WARP_INVERSE_MAP|cv2.INTER_LINEAR

def deskew(img):
 m = cv2.moments(img)
 if abs(m['mu02']) < 1e-2:
  return img.copy()
 skew = m['mu11']/m['mu02']
 M = np.float32([[1, skew, -0.5*SZ*skew], [0, 1, 0]])
 img = cv2.warpAffine(img,M,(SZ, SZ),flags=affine_flags)
 return img

def hog(img):
 gx = cv2.Sobel(img, cv2.CV_32F, 1, 0)
 gy = cv2.Sobel(img, cv2.CV_32F, 0, 1)
 mag, ang = cv2.cartToPolar(gx, gy)
 bins = np.int32(bin_n*ang/(2*np.pi)) # quantizing binvalues in (0...16)
 bin_cells = bins[:10,:10], bins[10:,:10], bins[:10,10:], bins[10:,10:]
 mag_cells = mag[:10,:10], mag[10:,:10], mag[:10,10:], mag[10:,10:]
 hists = [np.bincount(b.ravel(), m.ravel(), bin_n) for b, m in zip(bin_cells, mag_cells)]
 hist = np.hstack(hists)  # hist is a 64 bit vector
 return hist

img = cv2.imread('digits.png')
gray = cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
#print("gray shape=",gray.shape)
# Now we split the image to 5000 cells, each 20x20 size from 1000x2000[rowsxcols] pixel
#先將gray 1000x2000 [rowsxcols] pixel ,row=1000/50 =50個20pixel
#再將產生的row 的cols =2000/100 =100個20pixel
cells = [np.hsplit(row,100) for row in np.vsplit(gray,50)]
#所以cells 為一50x100 的list 每一物件為20x20 pixel

# First half is trainData, remaining is testData
train_cells = [ i[:50] for i in cells ]  #i=0-49 =50個  total =50x50 =2500 個20x20pixel
test_cells = [ i[50:] for i in cells]    #i=0-49 =50個 total =50x50 =2500 個20x20pixel
#so now train_cells and test_cells =50x50[20x20] list
#transfer to [2500][20x20] list
train = list(sum(train_cells, []))
test = list(sum(test_cells, []))

######    Now training   ########################
deskewed=[0]*2500
hogdata=[0]*2500
for i in range(2500):
 deskewed[i]=deskew(train[i])
 hogdata[i] =hog(deskewed[i])

traindata= np.array(hogdata).astype(np.float32)
#can not use np.float64 ,must use np.int32
responses = np.int32(np.repeat(np.arange(10),250)[:,np.newaxis])

##=====SVM=====================
#SVM in OpenCV 3.1.0 for Python
# Train the SVM
SVM = cv2.ml.SVM_create()
SVM.setType(cv2.ml.SVM_C_SVC)
SVM.setKernel(cv2.ml.SVM_LINEAR)
#SVM.setDegree(0.0)
#SVM.setGamma(0.0)
#SVM.setCoef0(0.0)
#SVM.setC(0)
#SVM.setNu(0.0)
#SVM.setP(0.0)
#SVM.setClassWeights(None)
SVM.setTermCriteria((cv2.TERM_CRITERIA_COUNT, 100, 1.e-06))
SVM.train(traindata, cv2.ml.ROW_SAMPLE, responses)
#predict
#output = SVM.predict(samples)[1].ravel()
#SVM.save('svm_data.dat')
#SVM.save("svm_data.xml")
#SVM.load("svm_data.xml")
#SVM = cv2.ml.SVM_load('svm_data.xml')
######    Now testing  ########################
#get test data
deskewed=[0]*2500
hogdata=[0]*2500
for i in range(2500):
 deskewed[i]=deskew(test[i])
 hogdata[i] =hog(deskewed[i])
#========================
testData = np.float32(hogdata).reshape(-1,bin_n*4)
result = SVM.predict(testData)

#######   Check Accuracy   ########################
#if result[1].astype(np.int32)==responses 就是match
mask = result[1].astype(np.int32)==responses
correct = np.count_nonzero(mask)
print("correct =",correct)
print (correct*100.0/len(result[1]))

###### Predict testing 2 ########################
#input image data  20x20 pixel
Input_Numer=[0]*10
img_num =[0]*10
deskewed_r =[0]*10
hogdata_r =[0]*10
img_res =[0]*10
testData_r=[0]*10
result=[0]*10
result_str=[0]*10
Input_Numer[0]="0.jpg"
Input_Numer[1]="1.jpg"
Input_Numer[2]="2.jpg"
Input_Numer[3]="3.jpg"
Input_Numer[4]="4.jpg"
Input_Numer[5]="5.jpg"
Input_Numer[6]="6.jpg"
Input_Numer[7]="7.jpg"
Input_Numer[8]="8.jpg"
Input_Numer[9]="9.jpg"
font = cv2.FONT_HERSHEY_SIMPLEX
for i in range(10):  #input 10 number
 img_num[i] = cv2.imread(Input_Numer[i],0)
 deskewed_r[i]=deskew(img_num[i])
 hogdata_r[i] =hog(deskewed_r[i])
 #white screen
 img_res[i] = np.zeros((64,64,3), np.uint8)
 img_res[i][:,:]=[255,255,255]
 #==predict==
 testData_r[i] = np.float32(hogdata_r[i]).reshape(-1,bin_n*4)
 result[i] = SVM.predict(testData_r[i])

 print("result[1][0][0] =",result[i][1][0][0].astype(np.int32)) #change type from float32 to int32
 result_str[i]=str(result[i][1][0][0].astype(np.int32))
 if result[i][1][0][0].astype(np.int32)==i:
  cv2.putText(img_res[i],result_str[i],(15,52), font, 2,(0,255,0),3,cv2.LINE_AA)
 else:
  cv2.putText(img_res[i],result_str[i],(15,52), font, 2,(255,0,0),3,cv2.LINE_AA)
#===drawing result======
Input_Numer_name = ['Input 0', 'Input 1','Input 2', 'Input 3','Input 4',\
     'Input 5','Input 6', 'Input 7','Input8', 'Input9']


predict_Numer_name =['predict 0', 'predict 1','predict 2', 'predict 3','predict 4', \
     'predict 5','predict6 ', 'predict 7','predict 8', 'predict 9']

for i in range(10):
 plt.subplot(2,10,i+1),plt.imshow(img_num[i],cmap = 'gray')
 plt.title(Input_Numer_name[i]), plt.xticks([]), plt.yticks([])
 plt.subplot(2,10,i+11),plt.imshow(img_res[i],cmap = 'gray')
 plt.title(predict_Numer_name[i]), plt.xticks([]), plt.yticks([])

plt.show()
```

## 機器學習(2)--使用OPENCV SVM實作手寫辨識（2018-11-13）

http://arbu00.blogspot.com/2016/11/2-opencv-svm.html

## MOD（2018-11-12）

☐ Eigenface
☐ Fisher face
☐ Aws亞馬遜
☐ Microsoft微軟

## 卷積神經網絡（2020-05-12）

https://cs231n.github.io/convolutional-networks/

卷積神經網絡與上一章中的普通神經網絡非常相似：它們由具有可學習的權重和偏見的神經元組成。每個神經元接收一些輸入，執行點積，並可選地跟隨其非線性。整個網絡仍然表示一個可區分的分數函數：從一端的原始圖像像素到另一端的類別分數。而且它們在最後一層（完全連接的）上仍然具有損失功能（例如SVM / Softmax），並且我們為學習常規神經網絡而開發的所有技巧/竅門仍然適用。

那有什麼變化呢？ConvNet架構明確假設輸入是圖像，這使我們可以將某些屬性編碼到架構中。這些使轉發功能更有效地實現，並大大減少了網絡中的參數數量。

## 結果

SVM 手寫辨識程式印出測試集的辨識準確率（正確數除以測試總數），並對 0 到 9 的單張手寫數字圖片逐張預測、標出預測結果（預測正確為綠字、錯誤為紅字）；筆記未記錄實際跑出的準確率數值。

## 小結

本筆記整理 SVM 手寫辨識的完整流程（deskew、HOG、SVM 訓練與預測、準確率計算）與 Eigenface／Fisherface、CNN 的概念，程式碼見各則原文；物件偵測的深度學習方法見 thesis 組的 yolo-models.md。

## 參考資料

- 機器學習(2)--使用OPENCV SVM實作手寫辨識：http://arbu00.blogspot.com/2016/11/2-opencv-svm.html
- 卷積神經網絡（cs231n）：https://cs231n.github.io/convolutional-networks/

## 研究流程圖、思維圖、時間表

```mermaid
flowchart TD
    A["讀取 digits.png"] --> B["切成 20x20 數字格"]
    B --> C["前半訓練，後半測試"]
    C --> D["deskew 矯正傾斜"]
    D --> E["HOG 特徵提取"]
    E --> F["SVM 訓練"]
    F --> G["SVM 預測測試集"]
    G --> H["計算辨識準確率"]
    H --> I["預測 0 到 9 手寫數字圖片"]
```

```mermaid
mindmap
  root((OpenCV 機器學習))
    SVM 手寫辨識
      deskew 矯正
      HOG 特徵
      線性核
      C 2.67
    資料
      digits.png
      5000 個 20x20 格
      訓練與測試各半
    人臉辨識
      Eigenface
      Fisherface
    CNN
      卷積神經網絡
      可學習權重
      影像輸入假設
    評估
      準確率計算
      單張數字預測
```

```mermaid
timeline
    title OpenCV 機器學習
    section 2018 年
      2018-11-12 : 人臉辨識模型筆記
      2018-11-13 : SVM 手寫辨識
    section 2019 年
      2019-05-09 : SVM 手寫辨識註解版
    section 2020 年
      2020-05-12 : 卷積神經網絡
```
