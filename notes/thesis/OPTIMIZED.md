# 論文筆記優化版（分支 thesis-optimize）

## 一句話
YOLO 船舶自動監測影像辨識，感知管線轉移到人形機器人視覺。

## 閱讀路徑（30 分鐘）
1. README.md — 索引與轉移章節
2. yolo-models.md — 模型比較與選型
3. ais-data.md — AIS 資料處理
4. examples/yolo_inference_example.py — 最小推論範例
5. thesis-writing.md — 寫作方法
6. tensorflow.md / ai-theory.md — 背景補充

## 結構優化
- 每篇開頭加「目的 / 輸入 / 輸出 / 結論」四行摘要
- 表格統一：模型、輸入尺寸、速度、精度、適用場景
- 程式碼與權重分離，範例不附權重
- 術語表：YOLO、NMS、AIS、邊緣運算、雙目深度

## 轉移人形機器人視覺檢查清單
- [ ] 目標類別重標（人、障礙、工具、門）
- [ ] 即時性：邊緣裝置 FPS 與延遲量測
- [ ] 雙目深度融合，距離估計驗證
- [ ] 隱私：人臉模糊、本地推論優先
- [ ] 安全：偵測失敗時的安全停止策略

## 後續分支計畫
- thesis-optimize：本優化，審閱後合併 main
- 未來：robot-vision 分支放機器人視覺實驗
