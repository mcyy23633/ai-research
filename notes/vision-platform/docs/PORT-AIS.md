# YOLO26 + 港務開放資料對照（第一階段）

## 目標
YOLO26 看見船（時間、船種、信心、bbox），港務開放資料補進出港紀錄，
用「時間窗 + 船種」產生候選匹配與分數；低信心或時間對不上只標
「未確認」，不硬配船名。

## 合法資料源
| 資料集 | 連結 | 更新 | 授權 |
|---|---|---|---|
| 高雄港進港預報次序 | https://data.gov.tw/dataset/8157 | 每10分 | 政府資料開放授權條款-第1版 |
| 高雄港最近24小時實際進/出港 | https://data.gov.tw/dataset/16826 | 每10分 | 政府資料開放授權條款-第1版 |
| 高雄港務分公司 Open Data 索引 | https://kh.twport.com.tw/zh-tw/opendata/OpenData?a=3001 | - | - |

欄位含 PORT、STATUS、VESSEL_CNAME/ENAME、WHARF_NAME、SIGNAL_DT、
ETA_DT、ETD_DT、LEAVE_DT、ACT_PORT_DT、SHIP_TYPE_NAME、CALL_SIGN、IMO。
擷取規則：5–15 分鐘一次即可；保存原始檔、抓取時間、來源網址；
公開時註明來源與授權；只發布 `redacted()`（船種/時間/方向/碼頭），
不整批轉載船名、IMO、呼號、代理公司。

## 程式
- `vision_platform/port_data.py`：`parse_port_data(bytes)` 解析 XML（Big5）/CSV，
  `fetch_resource(url)` 抓資料集頁列出的資源下載網址，
  `match_detection(detected_at, label, confidence, records)` 排名候選。
- `examples/port_match.py`：合成去識別範例，免網路可跑。
- `tests/test_port_match.py`：Big5 解析、去識別、匹配、低信心不配。

## 人工對照：直接用截圖分析
MarineTraffic / VesselFinder / ShipXY 禁止未授權自動抓取，因此人工對照
不寫爬蟲，改用截圖分析：
1. 使用者自行開啟地圖並截圖（截圖不進 GitHub）。
2. 人或視覺代理只讀截圖上可見欄位：船種、航向、航速、時間、位置脈絡。
3. 記錄成 `ScreenshotObservation` JSON（見 `vision_platform/screenshot.py`），
   note 不寫船名/MMSI/IMO；模組會再遮蔽 7–9 位數字識別碼。
4. `compare_screenshot(...)` 與 YOLO26 偵測比時間窗與船種，
   輸出 consistent / possible / unconfirmed，不推測船隻身分。
5. 公開只用 `redacted()` 結果與方法，不公開截圖與識別欄位。

## 後續階段
- 第二階段：航港局 AIS 正式申請/授權，或自有 AIS 接收器 +
  GPSD AIVDM / Arundale 解碼文件（連結見 `../../thesis/ais-data.md`）。
- 第三階段：視覺平台新增 `AISProvider` 介面
  （PortOpenData / AuthorizedAIS / ReceiverAIS / ManualScreenshot）。
