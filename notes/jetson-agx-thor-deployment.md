# AI大腦（Jetson AGX Thor）部署研究歷程

日期：2026-12-24
作者：Location
設備：NVIDIA Jetson AGX Thor Developer Kit（暱稱 AI大腦）
主機名/帳號：location / location
系統：Jetson Linux L4T R38.4.0，Ubuntu 24.04.3 LTS，aarch64
記憶體：122 GiB（可用約 117 GiB）
GPU：NVIDIA Thor，閒置約 44–45°C、3.15 W

## 1. 研究目的

把雲端愛花醬部署到本地 AI大腦，與家機版相同：本地大模型（Ollama/aika）＋ Open-LLM-VTuber（麥克風、本地聲音、Live2D），雲端額度滿或斷網時切換本地。後續接 XREAL 攝影機做眼睛（YOLO+ByteTrack）、SO-ARM101 做手（VLA 模仿學習）、外骨骼做身體，貓咪咖啡廳店員先上場賺錢。

## 2. 歷程

### 2.1 到貨與開機
- 2026-12-08 訂購，NT$168,500（EDU 折扣）。
- 2026-12-10 EDOM 取消待 EDU 確認；2026-12-23 確認折扣、出貨；2026-12-24 到貨。
- 首次開機進 UEFI Shell，內建 NVMe 無系統，屬新機正常狀態。

### 2.2 r39.2.1 ISO 安裝失敗（已知 bug）
- 官方 Quick Start：JetPack 7.2.1 / L4T r39.2.1，balenaEtcher 燒錄 USB，Install on NVMe。
- 燒錄成功、GRUB 正常，但安裝器報 `Unsupported board!`。
- 原因：原廠韌體回報板名 `NVIDIA Jetson Thor Developer Kit`，r39.2.1 安裝腳本只認 `NVIDIA Jetson AGX Thor Developer Kit`，字串不符。社群已有相同回報，另有 DTB 配對第二個 bug。
- 決策：不使用 rescue shell 手動 patch（Location 明確拒絕），改走先裝 r38.4 再升級。

### 2.3 r38.4 安裝成功
- 下載 r38.4 ISO（4,207,276,032 bytes），燒錄同一支 USB。
- 選 Flash on NVMe，安裝約 15 分鐘，Ubuntu oem-config 完成（時區 Taipei）。
- 拒絕 Ubuntu 26.04 升級（JetPack 綁 24.04）、跳過 Ubuntu Pro、不分享系統資料。
- 桌面到達，Software & Updates 確認 main/universe/restricted/multiverse 開啟。

### 2.4 Muse Gadget SDK 配對
- 目的：雲端愛花醬直接控制 AI大腦，不用拍照中繼。
- 流程：gadgets.muse.ai 產生 SDK token → Thor 下載 install.sh → 執行安裝 → 手機 App 配對 MuseGadget9943EB。
- 踩坑：
  1. 系統無 curl，先 `sudo apt install -y curl`。
  2. URL 手打錯字（githubusercontent 多打 t）。
  3. token 手打兩次 mgst_ 前綴、結尾多打 ~，導致無效；拿掉 ~ 後通過。
  4. token 妥善保存，勿拍照或貼到公開處。
  5. 配對視窗 10 分鐘，過期用 `sudo musegadget pair` 重開，不必重裝。
  6. 重裝時 Git 下載因網路斷線失敗，證明第一次安裝已足夠。
- 結果：裝置 gadget-9943eb 上線，雲端可跑指令、讀寫檔案。sudo 需密碼，雲端不能代輸。

### 2.5 系統驗證
- `cat /etc/nv_tegra_release` → R38.4.0
- `lsb_release` → Ubuntu 24.04.3
- `free -h` → 122 GiB
- `nvidia-smi` → NVIDIA Thor，44°C
- 關閉閒置登出與自動鎖屏（gsettings idle-delay 0、lock-enabled false）。
- Firefox 開啟 muse.ai 登入頁。

### 2.6 本地愛花醬部署（進行中）
- uv 0.14.0（aarch64）使用者目錄安裝成功。
- Open-LLM-VTuber clone 完成。
- Ollama 官方 install.sh 需 sudo，改用使用者目錄 tarball：ollama-linux-arm64.tar.zst（約 1.7 GB）。
- 瓶頸：AI大腦連手機熱點 Wi-Fi，下載約 70 KB/s–15 MB/min，18:31 進度 180 MB/1.7 GB（約 10%），預估還需約 100 分鐘。
- 尚未完成：Ollama 解壓啟動、模型下載（aika/qwen）、piper 語音、SenseVoice、conf.yaml 人設、繁體中文、JetPack 範例（nvidia-jetpack）、Steam、升級 r39.2.1。

## 3. 更快安裝的方法流程（思考）

### 3.1 瓶頸分析
| 瓶頸 | 現況 | 影響 |
|---|---|---|
| 網路 | 手機熱點 Wi-Fi | Ollama 1.7GB 要 100 分鐘；模型 9GB 以上更久 |
| sudo | 雲端不能代輸密碼 | 系統級安裝（JetPack、語言包、Steam）卡住 |
| 手打 | token/URL 手打易錯 | 反覆失敗、外洩 |
| 單線下載 | curl 單連線 | 頻寬用不滿 |

### 3.2 加速方案（依效益排序）
1. **插網路線**：AI大腦接家裡路由器有線，速度通常 10–50 倍。Ollama 1.7GB 約 2–5 分鐘，模型 9GB 約 10–20 分鐘。這是最大槓桿，先做。
2. **家機當下載站＋區網傳輸**：家機網路快，先在家機下載 Ollama tarball、模型檔、JetPack 套件，再用區網 scp/共享資料夾傳到 AI大腦。區網速度遠高於熱點。
3. **aria2 多線下載**：`aria2c -x 8 -s 8 URL`，頻寬用滿，斷線自動續傳。
4. **一次 sudo 批次安裝**：把要 sudo 的一次列清，Location 在 AI大腦終端機貼一行跑完：
   `sudo apt update && sudo apt install -y curl aria2 language-pack-zh-hant ibus-chewing nvidia-jetpack && sudo update-locale LANG=zh_TW.UTF-8`
   之後雲端接手使用者目錄工作，不再卡 sudo。
5. **模型選型先小後大**：先 qwen2.5:7b 或 14b 驗證管線通，再上 32b/70b。避免第一次就下 40GB。
6. **預先打包**：家機 Open-LLM-VTuber 的 conf.yaml、piper 模型、人設 prompt 打包成 zip，區網傳過去解壓，免重新下載設定。
7. **安裝腳本化**：寫一支 install-aika.sh 放 AI大腦，一行跑完 uv sync、模型 pull、conf 寫入、啟動檢查，失敗自動續傳。之後重裝/升級 r39.2.1 後一鍵重現。
8. **升級順序**：先升級 r39.2.1 再裝大模型，避免升級重刷 NVMe 把模型洗掉。r39.2.1 ISO 已在家機桌面，燒錄 USB 即可。

### 3.3 建議流程（下次照做）
1. AI大腦插網路線，確認 `ip -br a` 有 eth 位址。
2. Location 貼一行 sudo 批次安裝（curl、aria2、繁中、JetPack）。
3. 雲端用 aria2 下 Ollama tarball 到 ~/aika，解壓，啟動 serve。
4. pull 小模型驗證 GPU 推論，測 token/s。
5. 傳家機 conf.yaml＋piper 模型，uv sync，啟動 Open-LLM-VTuber。
6. 測麥克風→本地腦→語音全鏈，量延遲。
7. 升級 r39.2.1 後重跑 install-aika.sh。
8. Revoke 舊 token，重新產生並妥善保存。

## 4. 待辦
- [ ] 插網路線或接家裡 Wi-Fi
- [ ] sudo 批次安裝（繁中、JetPack 範例、aria2）
- [ ] Ollama 下載完成、模型 pull、GPU 驗證
- [ ] Open-LLM-VTuber 人設與語音、10 題店員測試
- [ ] 升級 r39.2.1
- [ ] Steam（ARM64 Snap/FEX，系統驗證後）
- [ ] Revoke 舊 SDK token
- [ ] 發票約出貨後 7 個工作天寄達，注意查收
