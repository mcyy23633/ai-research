# Hugging Face Datasets 加入萬能掃描：規格

> 目的：讓萬能掃描（所有事物辨識＋3D 建模＋數位孿生）掃到的資料，
> 能以標準格式貢獻到 Hugging Face Datasets 公共資料庫，
> 別人下載就能訓練，模型越學越強。給人用，也給最強 AI 機器人用。

## 一句話

萬能掃描 APP 匯出匿名貢獻包 → 上傳 Hugging Face Dataset repo →
公開下載訓練 → 新模型回饋 APP 與機器人。

## 資料集規格（Dataset repo 建議名：`universal-scan`）

```text
universal-scan/                 # Hugging Face Dataset repo
  README.md                     # Dataset Card（範本見 ../huggingface/DATASET-CARD.md）
  data/
    train.jsonl                 # 一列一筆掃描紀錄（欄位見下）
    validation.jsonl
  images/                       # 去識別裁切圖（選附）
  models3d/                     # OBJ / STL / PLY / glTF（選附）
  schema.json                   # 欄位定義（範本見 ../huggingface/schema.json）
```

## 每筆紀錄欄位（JSONL）

| 欄位 | 型別 | 說明 |
|---|---|---|
| `id` | string | 匿名 UUID，不含個資 |
| `label` | string | 類別（船隻／人／車／家具／醫療設備／未知…） |
| `confidence` | float | 辨識信心 0–1 |
| `bbox` | [x,y,w,h] | 正規化邊界框 |
| `timestamp` | string | ISO 8601（可只到小時） |
| `location_coarse` | [lat,lon] 或 null | 粗定位約 100 公尺，使用者選擇才附 |
| `image` | string 或 null | 裁切圖路徑（選附，已去識別） |
| `model3d` | string 或 null | 3D 模型檔路徑（選附） |
| `dimensions_m` | [l,w,h] 或 null | 真實尺寸（公尺） |
| `source` | string | `camera`／`upload-video`／`upload-image` |
| `license` | string | `CC-BY-4.0`（預設） |

## 貢獻流程（使用者選擇抓取與上傳分享）

1. APP 辨識完成後，使用者勾選同意貢獻（預設關，不同意不抓）。
2. 選擇附什麼：裁切圖／粗定位／時間／3D 模型，逐項可取消。
3. 預覽貢獻包（匿名、去識別、人物馬賽克），確認後匯出。
4. 上傳到 Hugging Face Dataset repo（需使用者自己的 HF 帳號與 token，
   token 只存在使用者裝置，不進 GitHub、不公開）。
5. 審核：格式驗證、去重、隱私檢查後合併進 `train.jsonl`。
6. 公開下載：`datasets.load_dataset("<user>/universal-scan")` 即可訓練。

## 船隻專區（自動船舶監測系統）

船舶監測 APP 只抓取分享船的東西：數據只收 boat 列、影像只裁船框，
沒偵測到船就不抓。船隻紀錄加 `ship_type` 欄位，
與港務開放資料、AIS 人工截圖對照方法見 [PORT-AIS.md](PORT-AIS.md)。

## 隱私與授權

- 預設不抓、不上傳；使用者明確勾選才貢獻。
- 人臉馬賽克、定位粗化約 100 公尺、不附船名／MMSI 等識別碼。
- 授權 CC BY 4.0，引用格式含論文連結
  https://hdl.handle.net/11296/stzf7g 。
- 商業 AIS 地圖不爬蟲；船位為估算，非 AIS 即時船位。

## 訓練回饋迴路

```text
大家掃描 → HF Dataset 累積 → 定期重訓 YOLO26 / 分割 / 3D 重建
        → 新模型發布 HF Model repo → APP 與機器人更新 → 辨識更準
```

## 待辦（需 Location 本人）

- 註冊 Hugging Face 帳號、建立 `universal-scan` Dataset repo。
- 把 Dataset Card 範本貼上 repo README，schema.json 放 repo 根目錄。
- APP 貢獻包上傳頁填入該 repo 網址。
