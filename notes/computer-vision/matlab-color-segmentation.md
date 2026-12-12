# 【MATLAB】顏色的圖像分割

**原文日期：2019-05-09。原文：[【初階】【MATLAB】【顏色的圖像分割】【使用範例】](https://mcyy23633.blogspot.com/2019/05/matlab.html)**
**來源：部落格「DR工坊」搬遷，內容為 Luo 原文。**

把一張彩色照片裡的臉部區域分割出來：RGB 轉 YCbCr，
用膚色的 Cb、Cr 範圍做二值化，再用形態學處理清掉雜訊，
最後用連通區域找出最大的那一塊，就是臉，畫上紅色虛線框。

## 摘要

本筆記記錄 2019-05-09 發表於部落格「DR工坊」的 MATLAB 顏色圖像分割範例：把彩色照片轉到 YCbCr 色彩空間，以膚色閾值（Y 0–256、Cb 100–127、Cr 138–170）做二值化，經 3×3 侵蝕、8×8 膨脹與填補孔洞的形態學處理，再以 `regionprops` 找出最大連通區域定位臉部，畫上紅色虛線框。

## 關鍵字

MATLAB、YCbCr、膚色分割、二值化、形態學處理、連通區域、regionprops、臉部定位

## 背景

本筆記為部落格「DR工坊」2019-05-09 的文章搬遷（見文首原文連結），內容為 Luo 原文。臉部定位是第一代人形機器人人臉偵測的傳統方法版（見「跟現在的關係」一節），以手工設定的膚色閾值特徵把目標從背景分出來。

![分割結果](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEj9Kfih1oclc824PzlGuQdxpGrsQBinRT2ytk4UtlNl5QQY0OBl6tQXW7YDRtrTKv7smL9NP7PPhq0jAz-zc63c2DMrgMroWsSwnCgH1MD2DAX4M-X255hMOOKy1-xlaDYKzYPU5MKVTLA/s1600/unnamed.png)

*上圖：分割過程的四格結果。原圖：*

![原圖 A.jpg](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjw6ExOZzdWX-a1nmCXGsAHM2E7tL7Zhr7TkkTiU30Zxmul3LIsSbQArOAsATCB7w0KNPzRpe8R3abFCufQRI5Phw9ENVxeqoZcf_1xjgWTr5a9syNVGNXbFdJUJIUktJwpk1NBezabfmk/s1600/A.jpg)

## 步驟

1. **RGB 到 YCbCr**：把顏色轉到亮度（Y）和色度（Cb、Cr）分開的空間，膚色在 Cb、Cr 上比較好抓。
2. **二值化**：Y 取 0–256，Cb 取 100–127，Cr 取 138–170，三個通道同時符合才算膚色。
3. **形態學處理**：3×3 侵蝕、8×8 膨脹、填補孔洞，把碎掉的小區域清掉。
4. **連通區域提取**：用 `regionprops` 找最大面積的區域，取它的中心點當臉的位置，畫紅色虛線框。

## 完整程式碼

```matlab
%---------------------------------------------------------------------------------------------------------------------
%前置清除工作
clear;        %清空變數
close all;   %清空視窗
clc;         %清空計算
%---------------------------------------------------------------------------------------------------------------------
%前置準備圖像工作
RGB = imread('A.jpg');%讀取圖像(請自行更變圖片)+定義"RGB"
figure('name','過程');%視窗名稱
subplot(2,2,1);       %設定圖塊位置(1)
imshow(RGB);          %導入原圖
title('A.jpg');       %顯示圖像顯示標題
%---------------------------------------------------------------------------------------------------------------------
%步驟一、RGB到YCBCR的色彩空間轉換。
YCBCR = rgb2ycbcr(RGB); %導入轉換ycbcr套件，定義"YCBCR"
subplot(2,2,2);         %設定圖塊位置(2)
imshow(YCBCR);          %導入YCBCR處理過的圖
title('RGB轉YCBCR');    %設定圖名
Y_MIN = 0;   %定義Y(灰階亮度)最小值=0
Y_MAX = 256; %定義Y(灰階亮度)最大值=256
Cb_MIN = 100;%定義Cb(藍色部分亮度差異值)最小值=100
Cb_MAX = 127;%定義Cb(藍色部分亮度差異值)最大值=127
Cr_MIN = 138;%定義Cr(紅色部分亮度差異值)最小值=138
Cr_MAX = 170;%定義Cr(紅色部分亮度差異值)最小值=170
%---------------------------------------------------------------------------------------------------------------------
%步驟二、用各個通道的閾值對圖像進行二值化。
threshold=roicolor(YCBCR(:,:,1),Y_MIN,Y_MAX)&roicolor(YCBCR(:,:,2),Cb_MIN,Cb_MAX)&roicolor(YCBCR(:,:,3),Cr_MIN,Cr_MAX);%定義"threshold"閾值(極限門檻值)進行二值化處理
subplot(2,2,3);%設定圖塊位置(3)
imshow(threshold);%導入二值化處理的圖
title('YCBCR+二值化');%設定圖名
%---------------------------------------------------------------------------------------------------------------------
%步驟三、形態學處理
erodeElement = strel('square', 3) ;             %侵蝕效果設定[3]
dilateElement=strel('square', 8) ;              %膨脹效果設定[8]
threshold = imerode(threshold,erodeElement);    %侵蝕
threshold = imdilate(threshold, dilateElement); %膨脹
threshold = imfill(threshold,'holes');          %填補孔洞
subplot(2,2,4);                                 %設定圖塊位置(4)
imshow(threshold);                              %導入形態處理過的圖
title('形態處理');                              %設定圖名
%---------------------------------------------------------------------------------------------------------------------
%步驟四、連通區域提取。
stats = regionprops(threshold, 'basic');%定義"stats"，然後讓二值化的圖導入函數庫測量影象區域
figure('name','處理結果') %建立新視窗
[C,area_index]=max([stats.Area]);%定義"C"定義"area_index"
face_locate=[stats(area_index).Centroid(1),stats(area_index).Centroid(2)];%定義"face_locate"，定義位置
imshow(RGB); %導入原圖
title('定位臉部區域'); %設定圖名
rectangle('Position',[stats(area_index).BoundingBox],'LineWidth',2,'LineStyle','--','EdgeColor','r');
%臉部繪製紅色框架
```

## 跟現在的關係

- 臉部定位是第一代人形機器人人臉偵測的傳統方法版，現在用深度學習做同一件事。
- YCbCr 膚色閾值這種手工特徵，後來都被學出來的特徵取代了，但思路沒變：先把目標從背景分出來。

## 結果

程式輸出四格分割過程圖（原圖、RGB 轉 YCbCr、二值化、形態處理）與一張處理結果圖：最大連通區域的中心點即臉部位置，原圖上以紅色虛線框標出該區域的 BoundingBox。

## 小結

本筆記以 YCbCr 膚色閾值、形態學處理與連通區域提取完成臉部區域分割，完整程式碼見「完整程式碼」一節；手工特徵的思路後來由深度學習學出來的特徵取代（見「跟現在的關係」）。

## 參考資料

- 部落格原文：（2019-05-09），https://mcyy23633.blogspot.com/2019/05/matlab.html

## 研究流程圖、思維圖、時間表

```mermaid
flowchart TD
    A["讀取彩色照片"] --> B["RGB 轉 YCbCr"]
    B --> C["二值化：膚色閾值"]
    C --> D["形態學處理：侵蝕、膨脹、填補孔洞"]
    D --> E["regionprops 連通區域提取"]
    E --> F["最大面積區域即臉部"]
    F --> G["取中心點，畫紅色虛線框"]
```

```mermaid
mindmap
  root((MATLAB 顏色圖像分割))
    色彩空間
      RGB
      YCbCr
      亮度與色度分離
    膚色二值化
      Y 0-256
      Cb 100-127
      Cr 138-170
    形態學處理
      侵蝕 3x3
      膨脹 8x8
      填補孔洞
    連通區域
      regionprops
      最大面積
      中心點定位
    應用
      臉部定位
      人形機器人人臉偵測
```

```mermaid
timeline
    title MATLAB 顏色圖像分割
    section 2019 年
      2019-05-09 : 部落格原文發表
      2019-05-09 : RGB 轉 YCbCr 膚色分割範例
```
