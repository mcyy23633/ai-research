# 自動船舶監測系統

論文「自動船舶監測系統」相關的 Google Keep 筆記，共 91 則（2016–2024）。

論文連結：https://hdl.handle.net/11296/stzf7g

## 論文資訊

| 項目 | 內容 |
|---|---|
| 題名 | 自動船舶監測系統 |
| 英文題名 | Automatic Ship Monitoring System |
| 論文連結 | https://hdl.handle.net/11296/stzf7g |
| 學位 | 碩士論文 |
| 年份 | 2023 |
| 語言 | 中文 |
| 研究主題 | YOLO 即時物件偵測、AIS 船舶自動識別、QGIS 地圖對照、船舶監測與警示 |
| 關鍵詞 | YOLO；卷積神經網路 CNN；物件偵測；AIS；QGIS；mAP；邊緣運算；人形機器人視覺；萬能掃描；3D 建模；數位孿生 |
| 作者／教授 | 已遮蔽 |


主題分五個檔案：

- [yolo-models.md](yolo-models.md)：YOLO 模型架構、評估指標、資料增強腳本
- [ais-data.md](ais-data.md)：AIS 資料、船隻資料、QGIS 地圖分析
- [tensorflow.md](tensorflow.md)：TensorFlow 環境、物件偵測 API、Colab
- [thesis-writing.md](thesis-writing.md)：論文本文、架構、參考文獻、實驗設備、研究所歷程
- [ai-theory.md](ai-theory.md)：本地端模型、AI 模型網站、Unity + GPT

樹莓派上的 TensorFlow 物件檢測教學已收錄在電腦視覺筆記：[raspberry-pi-tensorflow-object-detection.md](../computer-vision/raspberry-pi-tensorflow-object-detection.md)，這裡不再重複。

計數基準：共 91 則為 Google Keep 原始則數；索引表所列為各檔案內的筆記標題與日期。

## 從船舶監測到人形機器人視覺

這份論文筆記的後續方向不是港口或海事生意，而是把當年的影像辨識經驗轉移到人形機器人視覺：

- **感知管線相同**：攝影機擷取 → 前處理 → YOLO 偵測 → 後處理（NMS、追蹤）→ 決策。船舶監測看的是船，人形機器人看的是人、物體、障礙物與可抓取目標，換的是類別與資料集，管線不用重寫。
- **資料要重標**：船隻資料集不能直接拿來辨識人或日常物體；轉移的是標註流程、資料增強、mAP/IoU 評估方法與訓練經驗，新場景要重新蒐集與標註。
- **即時性是關鍵差異**：船舶監測容忍秒級延遲；機器人避障與抓取需要低延遲推論，模型要往輕量化與邊緣運算（例如 Jetson 等嵌入式 GPU）走，並實測 FPS 與延遲，不能只看 mAP。
- **雙目與深度**：單目偵測只給 2D 框；機器人還需要距離與 3D 位置，後續要接雙目視差或深度感測，把偵測框轉成可行動的空間座標。
- **隱私與安全**：機器人身邊都是人，影像處理以本地端為優先，不必要的影像不要上傳或保存。

### 程式碼範例

- [examples/yolo_inference_example.py](examples/yolo_inference_example.py)：最小可跑的 YOLO 推論範例（OpenCV DNN 載入 YOLOv4 權重），示範前處理、推論、NMS 後處理，以及如何把類別表從船隻換成人形機器人視覺的目標類別。權重檔請自行從 YOLOv4 官方釋出下載，範例不附權重。

## 索引

| 標題 | 日期 | 來源標籤 | 檔案 |
| --- | --- | --- | --- |
| 類神經網路架構 | 2021-04-20 | [學術]論文 | yolo-models.md |
| 關於YOLO網路 | 2021-04-18 | [學術]論文、LV.3 [YOLOv4] | yolo-models.md |
| （無標題，圖片筆記） | 2021-04-19 | [學術]論文、LV.3 [YOLOv4] | yolo-models.md |
| 計算mAP | 2021-05-07 | [學術]論文 | yolo-models.md |
| 類神經網路架構（長文版） | 2021-05-07 | [學術]論文 | yolo-models.md |
| YOLO | 2021-05-07 | [學術]論文 | yolo-models.md |
| mAP | 2021-05-01 | [學術]論文 | yolo-models.md |
| colab | 2024-01-05 | LV.3 [YOLOv4] | yolo-models.md |
| 腳本 | 2021-12-08 | LV.3 [YOLOv4] | yolo-models.md |
| MAP(mean average precision) | 2021-12-09 | LV.3 [YOLOv4] | yolo-models.md |
| IOU(Intersection over Union) | 2021-12-09 | LV.3 [YOLOv4] | yolo-models.md |
| （無標題）YOLO9000 連結筆記 | 2021-12-08 | LV.3 [YOLOv4] | yolo-models.md |
| 而 YOLOv4 模型的架構由三部分組成 | 2021-12-08 | LV.3 [YOLOv4] | yolo-models.md |
| 什麼是Bag-of-Freebies、Bag-of-Specials、tricks? | 2021-12-08 | LV.3 [YOLOv4] | yolo-models.md |
| YOLOv4 | 2021-04-20 | LV.3 [YOLOv4] | yolo-models.md |
| 該研究的主要貢獻如下： | 2021-12-08 | LV.3 [YOLOv4] | yolo-models.md |
| （無標題）res_block / YOLOv3 筆記 | 2021-04-30 | LV.3 [YOLOv4] | yolo-models.md |
| （無標題）Yolo_v3_Structure 架構圖記事 | 2021-04-30 | LV.3 [YOLOv4] | yolo-models.md |
| （無標題）YOLOv3 加深網絡筆記 | 2021-04-30 | LV.3 [YOLOv4] | yolo-models.md |
| （無標題）k-means bounding box priors 筆記 | 2021-04-30 | LV.3 [YOLOv4] | yolo-models.md |
| （無標題）COCO AP / 推論時間比較圖記事 | 2021-04-30 | LV.3 [YOLOv4] | yolo-models.md |
| 常用術語 | 2021-04-30 | LV.3 [YOLOv4] | yolo-models.md |
| 研究背景 | 2021-04-16 | [學術]論文 | ais-data.md |
| QGIS | 2021-04-19 | [學術]論文、[學術]AIS | ais-data.md |
| 研究資料來源 | 2021-04-18 | [學術]論文、LV.3 [YOLOv4] | ais-data.md |
| AIS樞紐分析 | 2021-05-07 | [學術]論文 | ais-data.md |
| AIS | 2021-05-07 | [學術]論文 | ais-data.md |
| 資料來源 | 2021-05-07 | [學術]論文 | ais-data.md |
| AIS地圖網站 | 2020-11-30 | [學術]AIS | ais-data.md |
| AIS技術文章 | 2020-11-30 | [學術]AIS | ais-data.md |
| 船舶自動識別系統（AIS） | 2021-12-08 | [學術]AIS | ais-data.md |
| AIS解碼器 | 2020-11-30 | [學術]AIS | ais-data.md |
| （無標題）ITU 連結筆記 | 2020-09-28 | [學術]AIS | ais-data.md |
| AIS的功能 | 2020-09-28 | [學術]AIS | ais-data.md |
| ARGOS系統 漁船系統 | 2020-11-02 | [學術]1061547104碩士 | ais-data.md |
| AIS船舶監控系統 設備 | 2020-10-18 | [學術]1061547104碩士 | ais-data.md |
| Windows 搭建Tensorflow-GPU 環境(Anaconda + Tensorflow-GPU+ CUDA+ cuDNN) | 2020-04-07 | LV.3 [Tensorflow] | tensorflow.md |
| 相關網站 | 2018-11-19 | LV.3 [Tensorflow] | tensorflow.md |
| 對象檢測API啟動方式 | 2020-04-06 | LV.3 [Tensorflow] | tensorflow.md |
| 在树莓派设备上编译 tensorflow 源代码 | 2020-04-04 | LV.3 [Tensorflow] | tensorflow.md |
| 資料科學・機器・人 | 2020-05-22 | LV.3 [Tensorflow] | tensorflow.md |
| 基於YOLO模型之自動船舶監測系統 | 2021-04-20 | [學術]論文 | thesis-writing.md |
| 參考論文文獻 | 2021-04-20 | [學術]論文 | thesis-writing.md |
| 論文架構 | 2021-04-19 | [學術]論文 | thesis-writing.md |
| 結論 | 2021-04-18 | [學術]論文 | thesis-writing.md |
| 研究方法 | 2021-04-17 | [學術]論文 | thesis-writing.md |
| 摘要 | 2018-11-16 | [學術]論文 | thesis-writing.md |
| 論文架構（第 2 則） | 2021-05-11 | [學術]論文 | thesis-writing.md |
| 模型loss曲線圖 | 2021-05-07 | [學術]論文 | thesis-writing.md |
| 實驗結果 | 2021-05-07 | [學術]論文 | thesis-writing.md |
| 攝影頭硬體規格 | 2021-05-07 | [學術]論文 | thesis-writing.md |
| 攝影接收器規格 | 2021-05-07 | [學術]論文 | thesis-writing.md |
| 電腦硬體規格 | 2021-05-07 | [學術]論文 | thesis-writing.md |
| 結續與未來展望 | 2021-05-07 | [學術]論文 | thesis-writing.md |
| （無標題）HBS-3600T PLUS | 2021-04-30 | [學術]論文 | thesis-writing.md |
| 水下70米紅外線攝影機（2.8-8mm可變焦）GC-AHD70 | 2021-04-30 | [學術]論文 | thesis-writing.md |
| （無標題）參考文獻（純文字版） | 2021-04-30 | [學術]論文 | thesis-writing.md |
| 內文 | 2018-11-16 | [學術]論文 | thesis-writing.md |
| 論文網站 | 2018-05-23 | [學術]論文 | thesis-writing.md |
| 聊天機器人的開發思路 | 2018-05-24 | [學術]論文 | thesis-writing.md |
| 與我的研究內容一樣，該怎麼辦？ | 2021-12-08 | [學術]論文 | thesis-writing.md |
| 論文 | 2023-09-13 | [學術]1061547104碩士 | thesis-writing.md |
| steam | 2020-06-07 | [學術]1061547104碩士 | thesis-writing.md |
| 碩一下學期6月期末報告 | 2018-05-31 | [學術]1061547104碩士 | thesis-writing.md |
| 5分鐘演講稿 | 2022-04-21 | [學術]1061547104碩士 | thesis-writing.md |
| 程式員思維 | 2019-06-17 | [學術]1061547104碩士 | thesis-writing.md |
| （無標題）雙相機矩陣清單 | 2019-01-25 | [學術]1061547104碩士 | thesis-writing.md |
| 蒲老師 所堅持的 | 2018-11-12 | [學術]1061547104碩士 | thesis-writing.md |
| 需要購買設備 | 2018-06-28 | [學術]1061547104碩士 | thesis-writing.md |
| 目前學分 | 2018-05-31 | [學術]1061547104碩士 | thesis-writing.md |
| 主要寫遊戲 可以機器人 物件導向 | 未確認 | [學術]1061547104碩士 | thesis-writing.md |
| 程式練習遊戲 | 未確認 | [學術]1061547104碩士 | thesis-writing.md |
| 準備軟體 | 2017-12-20 | [學術]1061547104碩士 | thesis-writing.md |
| 未來工作比較需要的學習目標 | 未確認 | [學術]1061547104碩士 | thesis-writing.md |
| 海事資訊科技研究所碩士班一甲 | 未確認 | [學術]1061547104碩士 | thesis-writing.md |
| 搞定研究老師 | 未確認 | [學術]1061547104碩士 | thesis-writing.md |
| 統編 [學校已遮蔽] | 未確認 | [學術]1061547104碩士 | thesis-writing.md |
| 影像辨識 PH2.5 田野調查 專用軟件 | 2018-11-13 | [學術]1061547104碩士 | thesis-writing.md |
| 碩二上學期作業 | 未確認 | [學術]1061547104碩士 | thesis-writing.md |
| （無標題）專案清單 | 未確認 | [學術]1061547104碩士 | thesis-writing.md |
| 碩二任務 | 未確認 | [學術]1061547104碩士 | thesis-writing.md |
| 作業 | 未確認 | [學術]1061547104碩士 | thesis-writing.md |
| 試試看 | 未確認 | [學術]1061547104碩士 | thesis-writing.md |
| python | 未確認 | [學術]1061547104碩士 | thesis-writing.md |
| 海底潛水用VR模擬狀況 | 未確認 | [學術]1061547104碩士 | thesis-writing.md |
| 帶的東西 | 未確認 | [學術]1061547104碩士 | thesis-writing.md |
| 交報告 | 未確認 | [學術]1061547104碩士 | thesis-writing.md |
| 碩士準備 | 2016-10-25 | [學術]1061547104碩士 | thesis-writing.md |
| 本地端A模型 | 2024-03-15 | [學術]人工智慧理論 | ai-theory.md |
| AI模型網站 | 2024-03-15 | [學術]人工智慧理論 | ai-theory.md |
| Unity+GPT | 2024-03-01 | [學術]人工智慧理論 | ai-theory.md |
