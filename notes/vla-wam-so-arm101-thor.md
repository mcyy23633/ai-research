# 從 VLA 到 WAM：SO-ARM101、Jetson AGX Thor 與人形 AI 的模型路線（2026-12-22）

## 摘要

2026 年下半年，機器人基礎模型出現兩條清楚分開的路線：一條是已經可以下載、微調、部署的 **VLA（Vision-Language-Action，視覺-語言-動作模型）**，例如 SmolVLA 與 NVIDIA Isaac GR00T N1.7；另一條是 NVIDIA 在 2026 年 11 月 CoRL 公布的 **GR00T 2**，屬於 **WAM（World-Action Model，世界-動作模型）**，同時預測未來影像與機器人動作，但截至 2026-12-22 仍是 early access coming soon，公開權重與授權條款尚未釋出。

對低成本手臂（SO-ARM101／SO-101）加邊緣運算（Jetson AGX Thor）的開發路線，結論很實際：

1. **現在能動手的是 LeRobot + SmolVLA／GR00T N1.7**：LeRobot 最新版 0.7.1 已於 2026-12-10 上架 PyPI，原生支援 SO101，模型清單同時包含 GR00T N1.7、SmolVLA 與多個 world model。
2. **GR00T 2 值得追蹤但還不能排進實作時程**：它的價值在「人類示範跨身體轉移」與「少量示範快速適應」，這正好對應穿戴式外骨骼收集人類動作、再轉給獨立人形機器人的雙模式構想（見 [exoskeleton-dual-mode.md](exoskeleton-dual-mode.md)）；但在權重公開前，只能做資料格式與介面預留，不能假設可以下載微調。

## VLA 與 WAM 的差異

| 面向 | VLA（SmolVLA、GR00T N1.7） | WAM（GR00T 2） |
| --- | --- | --- |
| 輸入 | 影像、語言指令、機器人狀態 | 近期影像、語言指令、機器人狀態 |
| 輸出 | 動作（通常是一段 action chunk） | 未來影像與動作一起生成，再執行 action chunk、重複循環 |
| 學到的東西 | 「看到什麼、聽到什麼指令，就做什麼動作」的對應 | 「世界會如何變化」加上「用什麼動作造成那個變化」 |
| 架構重點 | 視覺-語言骨幹接動作頭 | 單一 diffusion transformer 同時去噪未來影像與動作；每個機器人身體再用小型 per-robot head 轉成馬達命令 |
| 資料來源 | 主要是機器人遙操作示範與社群資料 | 大量人類第一人稱影片 + 手持／穿戴示範裝置 + 機器人遙操作 |
| 跨身體轉移 | 依模型而定，通常需要目標機器人的示範資料微調 | 設計目標就是跨身體：人類、手持夾爪、穿戴手示範的技能可轉到沒練過該任務的機器人 |
| 目前可用性 | 可下載、可微調（LeRobot 內建） | early access coming soon，權重未公開 |

白話講：VLA 像「看著畫面直接反應下一步」；WAM 多了一層「先想像做完之後畫面會變成怎樣」，因此能從人類影片學物理互動，也更容易被上層推理模型指揮與糾錯。

## GR00T 2：已公布的數字（NVIDIA 官方研究頁）

- **預訓練資料**：402,730 小時人類第一人稱工作影片、10,184 小時手持 UMI 夾爪示範（2,897 個任務）、23,500 小時機器人遙操作；機器人資料涵蓋平行夾爪手臂（YAM、Franka）、靈巧手（Sharpa、Wuji）與 Unitree G1 人形機器人。其中 100,000 小時人類影片以 Human-1M-100K 公開在 Hugging Face。
- **人類影片的縮放效應**：在 72 個下游任務上，人類影片比例由 0 增至 100% 時，影像 rollout 任務進度由 64% 升至 77%，真機任務進度由 50% 升至 70%。
- **Zero-shot 與 few-shot**：50 個目標機器人沒見過的任務（只在人類影片或其他機器人上出現），zero-shot 成功率 40%，且 50 個任務中有 40 個至少成功一次；每任務 1 次示範升至 71%；5 次示範（每任務不到 3 分鐘機器人資料）升至 95%，適應方式是單張 RTX 5090 上 30 分鐘 LoRA 微調。
- **靈巧操作**：少量 post-training 後，雙手 22-DoF Sharpa 靈巧手可做長時程任務，例如裝 GB300 記憶體模組 85%、組裝玩具卡車 65%。
- **真機強化學習**：三個接觸豐富的插入任務，成功率由監督式 post-training 的 40–76% 提升到 88–96%。
- **推理模型指揮（agentic control）**：上層推理模型透過 WAM API 把 GR00T 2 當工具呼叫、拆步驟、檢查進度、掉落時修復；三種玩具組裝各 100 次試驗成功 97 次以上，同一 policy 沒有推理模型時為 71–84 次。
- **視覺指引（visual steering）**：規劃器在相機畫面上標出抓取點與放置點，短時程任務成功率由只有語言指令的 40% 升至 92%（YAM）。
- **GR00T 2 Lightning（機上即時版）**：較小的 transformer 加高壓縮影像表示，2B 參數等級，可直接在 Unitree G1 人形機器人本體的 Jetson Thor 上運行，每次預測 124 ms；透過 SONIC 全身控制器執行走、彎腰、伸手、搬運等全身技能。注意：124 ms 是「每次預測」的延遲，實際控制頻率還取決於 action chunk 長度與底層控制器，不能直接換算成關節控制 Hz。

### 與雙模式外骨骼的關係：DexUMI

GR00T 2 研究頁特別展示了 **DexUMI**：一種與機器人手關節對齊的穿戴式外骨骼手，人戴著做示範，動作直接映射到機器人手；僅靠 DexUMI 示範，雙手機器人學會了準備香蕉優格、舀燕麥、劃火柴點燈等任務，機器人本身沒有該任務的遙操作資料。

這對「穿戴模式收集人類動作 → 獨立模式機器人執行」的雙模式構想是一個直接的外部佐證：穿戴裝置不只是輔助出力，也可以是**示範資料的收集介面**。差異在於 DexUMI 目前是手部裝置；下肢／全身外骨骼要做到同樣的映射，還需要關節角度、力矩與步態相位的同步記錄，這是尚未有公開成品的部分。

## LeRobot 0.7.1：現在可實作的那一條

- **版本**：LeRobot 0.7.1 於 2026-12-10 上架 PyPI（wheel 與 sdist 均附 provenance）；0.7.0 於 2026-11-05 發布。
- **硬體**：原生支援 SO101、OpenARM、LeKiwi、Unitree G1、reBot B601、Koch、HopeJR、OMX、EarthRover 等；統一 `Robot` 介面（`get_observation`／`send_action`），自製機器人也可實作同一介面接入資料收集、訓練與視覺化工具。
- **安裝方式**：基礎安裝刻意輕量，用 extras 加功能，例如錄 SO-101 資料用 `lerobot[core_scripts,feetech]`，訓練用 `lerobot[training]`。
- **模型清單**：VLA 包含 Pi0、Pi0Fast、Pi0.5、GR00T N1.7、SmolVLA、XVLA、EO-1、MolmoAct2 等；World Models 包含 VLA-JEPA、LingBot-VA、FastWAM 等；另有模仿學習（ACT、Diffusion 等）與獎勵模型。也就是說，VLA 與 WAM 兩條路線在同一個框架裡可以共用資料格式與部署工具。
- **資料格式**：LeRobotDataset 以 Parquet 存狀態／動作、MP4 存影像，整合 Hugging Face Hub 分享。
- **部署**：真機運行用 `lerobot-rollout`，模擬評測用 `lerobot-eval`（如 LIBERO 基準）。

### SmolVLA 在 SO-101 上的實作流程（社群指南整理）

SmolVLA 約 450M 參數，預訓練主要來自低成本 SO-100 社群資料，文件範例即以 SO-101 為主。社群實作指南（2026 年 12 月對照官方文件整理）給出的流程是：

1. 安裝 LeRobot 0.7，帶 SmolVLA、Feetech、錄製與訓練 extras（需 Python 3.12 以上）。
2. 在機器人實際工作的位置與相機配置下，遙操作錄製約 50 個 episodes 作為起點。
3. 用 `lerobot-train` 微調 `lerobot/smolvla_base`（指南引用文件數字：20,000 steps 在單張 A100 約 4 小時）。
4. 用 `lerobot-rollout` 部署，必須沿用訓練時的相機名稱、任務字串與 robot id。

這些數字是社群指南轉述官方文件，尚未在本專案的硬體上實測；相機位置、光線與桌面配置改變時，50 episodes 是否足夠需要自己量測。

## 對 SO-ARM101 + Thor 路線的建議順序

1. **先跑通最小閉環**：SO-ARM101 leader/follower 遙操作 → LeRobot 錄資料 → SmolVLA 微調 → `lerobot-rollout` 真機執行。目標不是成功率，而是驗證資料格式、相機同步、關節映射與急停路徑。
2. **再比較 GR00T N1.7**：同一個 LeRobot 資料集換 policy，比較 SmolVLA 與 GR00T N1.7 在相同任務、相同 episodes 數下的成功率與推論延遲；GR00T N1.7 是目前 GR00T 家族最新公開 VLA（Cosmos 骨幹、商用授權，依 NVIDIA 產品頁）。
3. **Thor 上量測而不是推測**：記錄每個 policy 在 Jetson AGX Thor 上的單次預測延遲、action chunk 長度、實際執行頻率與溫度／功耗；GR00T 2 Lightning 在 G1 的 Thor 上 124 ms／次可作為量級參考，但不同模型與量化方式不能直接套用。
4. **資料先行、為 WAM 預留**：錄資料時同步保存多視角影像、關節狀態、力矩（若有）與語言指令；未來 GR00T 2 權重公開時，這批資料才有機會直接用於 few-shot 適應（官方數字是每任務 5 次示範、不到 3 分鐘）。
5. **安全層獨立於 policy**：policy 輸出必須經過關節角度／速度／力矩上限、碰撞與急停檢查後才送到馬達；穿戴模式下再加上人體接觸力上限。模型成功率數字來自實驗室任務，不能替代安全設計。

## 尚未驗證與缺口

- GR00T 2 權重、程式碼與授權條款截至 2026-12-22 未公開（NVIDIA 新聞稿僅稱 early access coming soon）；SO-101 這類低成本手臂是否在支援的 embodiment 清單內，未有公開資訊。
- SmolVLA／GR00T N1.7 在 Jetson AGX Thor 上的實際延遲與量化（FP8／NVFP4／INT4）效果，本專案尚未量測。
- 50 episodes 起點與 20,000 steps 訓練時間為文件／社群數字，未在本專案任務上驗證。
- DexUMI 式穿戴示範映射到下肢／全身外骨骼，尚無公開成品；步態資料的同步與標註方法待研究。

## 參考資料

- NVIDIA Research, GR00T 2: Scaling Robot Foundation Models for Generalization, Dexterity, and Adaptation — https://research.nvidia.com/labs/gear/gr00t-2/
- NVIDIA Newsroom, NVIDIA Open Models Advance Frontier for Enterprises and Industries（GR00T 2 early access coming soon）— https://nvidianews.nvidia.com/news/nvidia-open-models-advance-frontier-for-enterprises-and-industries
- NVIDIA Developer Forums, NVIDIA at CoRL 2026: Advancing Robot Learning（2026-11-09）— https://forums.developer.nvidia.com/t/news-nvidia-at-corl-2026-advancing-robot-learning/388596
- NVIDIA Isaac GR00T 產品頁（GR00T N1.7 為最新公開 VLA、GR00T 2 coming soon）— https://www.nvidia.com/en-us/industries/robotics/isaac-groot/?ref=thelgtm.dev
- LeRobot PyPI（0.7.1，2026-12-10；支援硬體與模型清單）— https://pypi.org/project/lerobot/
- LeRobot GitHub — https://github.com/huggingface/lerobot
- How to Run SmolVLA on a Real Robot Arm (SO-101)（社群指南，2026 年 12 月對照官方文件）— https://physicalfleet.io/blog/how-to-run-smolvla-on-a-real-robot-arm
- 相關筆記：[exoskeleton-dual-mode.md](exoskeleton-dual-mode.md)、[humanoid-gen1.md](humanoid-gen1.md)
