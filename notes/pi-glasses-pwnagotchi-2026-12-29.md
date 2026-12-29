# 樹莓派眼鏡串流、4G 模組與電子寵物（2026-12-29）

> Location — Humanoid AI / Vision / Wearable Robotics 研究筆記。
> 已驗證與未驗證分開標示；未驗證不宣稱完成。

## 1. 2024 AI 眼鏡原型復活：Raspberry Pi 5 + IMX708

- 手工疊板原型（Pi 5、相機模組、SMA 天線、透明壓克力殼）重新開機成功。
- 初次開機 SD 卡讀取失敗，重新插拔後進入 Raspberry Pi OS 桌面。
- 相機：IMX708，最高 4608×2592；實拍 1280×720 成功，非黑畫面。
- 遠端控制：SSH 金鑰免密碼、VNC 桌面；無螢幕（headless）可運作，拔螢幕省電。
- 通訊選擇：Wi-Fi 為主（影像串流需要頻寬）；藍牙僅適合指令/文字備用通道。

### 影像串流給 Jetson AGX Thor（AI 大腦）

- 第一次嘗試失敗：ffmpeg pipe 時間戳錯誤約 10 秒斷流；改直推後 Pi 離線，
  疑似低電壓警告下推流負載供電不足。
- 修正版成功：Pi 內建 libav 直接推 MPEG-TS/UDP，Thor 端 GStreamer
  `udpsrc → tsdemux → h264parse → nvv4l2decoder` 硬體解碼。
  - 1280×720、15fps：送出 293 幀，Thor 落檔 227 幀，親眼確認真實影像。
  - 1280×720、30fps、1.5Mbps：送出 443 幀，收到 423 幀（約 28fps，95.5%）。
  - 4Mbps 時 Wi-Fi UDP 掉包明顯；TCP 更差，不建議。
- 已驗證：串流落幀與畫面內容。未驗證：長時間穩定度。

### 接入本地 AI 視覺

- 比照既有 XREAL Eye 架構：串流幀 → qwen2.5vl:7b 每 20 秒繁體中文描述 →
  感知檔案 → agent 回答時讀取；Pi 來源 active 時優先於 XREAL Eye。
- Pi 端推流服務開機自啟（enabled 已驗證）；Thor 端接收服務維護最新幀。
- 實測：打字詢問「現在用 Pi 眼鏡看到什麼」，回覆與當時畫面一致
  （室內牆面圓形圖案、假人、黑帽子），連續三個描述週期一致。
- 未驗證：Pi 實際重開機自啟、語音回覆延遲（文字回覆約 44.5 秒偏慢，
  VL 與 LLM 同時跑 GPU 競爭）。

### Pi 優化（前後差異）

| 項目 | 優化前 | 優化後 |
|---|---|---|
| 串流 | 手動指令 30fps | 開機自啟服務 15fps（感知 20 秒一次足夠） |
| 溫度 | 閒置約 50–52°C，30fps 推流升至 62.6°C | 15fps 約 59.8°C，無降頻 |
| 電源 | 5A 警告 | 電壓實測健康；警告僅限制 USB 外設電流，CSI 相機不受影響。不覆寫保護設定，真正解法是官方 27W 5.1V/5A 電源 |
| 服務 | 列印/數據機/熱鍵服務運行中 | 已停用；桌面、VNC、藍牙保留 |
| Wi-Fi | 省電模式預設 | 已關閉省電，串流延遲更穩 |
| apt 快取 | 832MB | 釋放約 832MB |

- 系統更新刻意未做：Debian 12 Bookworm 有 453 個可更新套件，
  libcamera 改名與 ABI 變更曾造成相機失效案例；建議先備份 SD 卡映像再更新。

## 2. SIM7600G-H 全球通 4G 模組

- 規格：LTE Cat-4，支援 LTE FDD/TDD、WCDMA、2G 回落與 GNSS 定位，M.2 版；
  雙 SMA 天線（LTE + GNSS）。
- 現況：模組紅燈亮（有電），但 Pi USB 未列舉、無 ttyUSB / wwan 介面。
- 排查結論（多 AI 交叉討論）：最常見原因依序為電源能力與電容不足、
  UART 電平（模組 1.8V vs Pi 3.3V 需轉換）、PWRKEY 驅動方式
  （拉低 500ms–1 秒，經電晶體驅動，不要 GPIO 直拉）、
  ModemManager 搶佔序列埠、Pi 5 USB 電流限制。
- 下一步：查 PWRKEY 是否確實拉低開機；USB 模式 VID:PID 1e0e:9001，
  AT 埠通常為 ttyUSB2；GNSS 以 AT 指令開啟與讀取定位。
- 未驗證：4G 連網、GNSS 定位、APN 設定。

## 3. Pwnagotchi 電子寵物（Pi Zero + 電子紙）

- 方向：Pi Zero + Waveshare 2.13 吋電子紙，做成可攜式電子寵物，
  以 Pwnagotchi（開源 Wi-Fi 稽核學習專案）為基礎，研究自有網路環境。
- 電子紙 V4（SSD1680，250×122）為目前生產版，支援局部刷新；
  設定 `ui.display.type = "waveshare_4"`（部分映像為 `waveshare213inb_v4`），
  設錯會黑屏。
- 映像選擇：官方映像 2021 年停更，不支援 V4 與新板；改用社群維護的
  jayofelony 映像。
- SD 卡 128GB 已確認磁碟身分，燒錄前再次對照容量避免燒錯碟。
- 未驗證：燒錄、開機、電子紙顯示、白名單設定（自有網路加入白名單）。

## 4. Kinect v1 故障判定

- Kinect for Xbox 360 + 專用 12V 電源轉接器，綠燈亮但：
  Windows 11 家機與 Thor Linux 兩邊 USB 皆未列舉，無未知裝置。
- 已安裝微軟官方 Kinect SDK 1.8，相機仍無畫面；列舉缺失代表問題在
  轉接器供電、USB 線材或感應器硬體，驅動無法修復。
- 結論：該台 Kinect 大概故障，先擱置；深度眼睛改評估 RealSense D455
  （購買前查台灣價格與庫存，未下單）。

## 5. 研究整理

- 全部研究線整理成單一文件：人形 AI 主目標、Thor 大腦與本地 AI、
  XREAL 眼鏡與 QSPI 修 DP、視覺/YOLO、遊戲、咖啡廳 AI 店員、
  KVM 原型、本地 agent 合體；每項標示進度／已驗證／卡住／下一步。
- 關鍵路徑：QSPI 修 DP → 眼鏡顯示 → 咖啡廳實場試用 → 月費驗證 →
  機械手臂 → VLA 模仿學習。
- QSPI 零指令隨身碟方案經多 AI 交叉審查：TTY1 服務優於桌面 autostart、
  隨身碟填滿避免 casper 自動 writable 分割區覆蓋、離線 deb 本地 repo、
  刷機前先 USB 開機驗證到確認畫面，不直接刷。
