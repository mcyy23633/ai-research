# VRChat OSC × Jetson AGX Thor 本地 AI：移動、聊天、眼鏡麥克風與串流失敗紀錄（2026-12-26）

> 研究紀錄。架構：Windows PC 執行 VRChat 作為「身體」，Jetson AGX Thor 執行本地 AI 作為「大腦」，兩者以 VRChat 官方 OSC 介面連接。未驗證項目明確標記，不作為事實引用。

## 1. 架構與分工

| 元件 | 角色 | 已驗證功能 |
|---|---|---|
| Windows PC | VRChat 身體 | 桌面模式登入世界、角色移動、聊天框氣泡 |
| Jetson AGX Thor | 本地 AI 大腦 | 本地模型、語音管線、OSC 指令送出、AR 眼鏡麥克風輸入 |
| OSC（UDP 9000 接收） | 連接層 | 移動軸、聊天框、表情參數送入 VRChat |
| AR 眼鏡（USB 音訊） | 聽覺輸入 | 麥克風來源被 PipeWire 辨識並設為預設，錄音訊號非零 |

設計理由：VRChat 本體不適合在 ARM64 Linux 上執行（見第 5 節），因此採「身體與大腦分離」：身體跑在相容的 Windows 環境，大腦專注於模型、記憶與感測，兩者以標準協定連接。此分工與人形機器人的「代理人核心 + 身體執行」架構一致，可直接遷移。

## 2. VRChat 操作學習（桌面模式）

- 移動：W/A/S/D，滑鼠轉頭，Space 跳躍（世界允許時），C 蹲下，Z 趴下，Shift 衝刺 [1][2]。
- 選單：Esc 快速選單，R 動作選單（Action Menu，桌面模式以滑鼠點選確認）[2][3]。
- 聊天：Y 開啟聊天框輸入，打完按輸入框右邊的發送按鈕；頭上氣泡會過期消失，驗證時須立即截圖。T 不是聊天鍵（實測更正）。
- 麥克風：V 切換/按住通話 [1]。
- 手勢：Shift+F1 至 F8 [1]。
- 驗證方法：移動是否成功以「場景地標相對位移」截圖比對判定，不以按鍵送出或角色預覽判定；使用者親眼未看到即視為未成功。

## 3. OSC 控制實測

VRChat 官方支援以 OSC 作為輸入控制器與聊天框介面 [4]。實測結果：

### 3.1 啟用
- OSC 預設關閉；桌面模式按 R → Options → OSC → Enabled。
- OSC Debug Console 顯示收到封包，證明啟用成功。

### 3.2 聊天框
- 送 `/chatbox/input` 至 VRChat 接收埠（預設 9000），頭上氣泡顯示文字，鏡中亦可見。
- 聊天框上限 144 字；「顯示自己的對話框」需開啟才看得到自己的氣泡。
- 注意：部分中文字在 Debug 面板顯示缺字，氣泡中文完整性未逐字驗證（未驗證）。

### 3.3 移動
- 鍵盤短按位移太小且自動化無法持續按住，改用 OSC Input：持續送 `/input/Vertical`、`/input/Horizontal`（float 軸值）與 `/input/Run`，每 0.05 秒重送，結束歸零 [4]。
- 已驗證：前進、後退、左右平移、疾跑、跳躍、蹲下，皆以截圖地標位移確認；角色可跑動並以聊天框自言自語後安全停下。
- 失敗模式：聊天輸入框開啟時移動指令不生效；移動時間太短看不出位移。修正：先確認 VRChat 前景、聊天框關閉，再送持續移動。
- 未驗證：長距離導航、避障、邊走邊轉向的精準控制；表情參數的視覺效果未清楚截圖確認。

## 4. Thor 眼鏡麥克風與本地 AI

- AR 眼鏡以 USB 連接 Thor，音訊介面驅動綁定後，PipeWire 出現眼鏡麥克風來源，設為預設、音量 1.00、未靜音；3 秒錄音訊號 RMS 與峰值非零，證明不是零訊號。
- 本地 AI 頁面常聽中，喇叭為 HDMI/DP 輸出音量 1.00；問候語音測試成功。
- 啟動卡點曾發生：啟動腳本等待眼鏡麥克風來源出現而重試，後端延遲起來；重新偵測後來源出現，不需重插。
- 未驗證：真人戴眼鏡說話的辨識準確率、打斷（barge-in）體感、主動說話時機判斷。

## 5. Steam Remote Play 串流失敗：GLX BadDrawable

嘗試以 Steam 遠端暢玩讓 Thor 串流 Windows PC 的 VRChat 畫面並回送鍵鼠，結果失敗，精確卡點如下：

- 已驗證通的層：遠端暢玩已啟用、主機被發現、直接連線成功、授權成功、區域網路延遲約 10–19 ms 且無遺失（手機熱點不是卡點）。
- 失敗點：串流啟動後約 2 秒失敗（`streaming result: Failed code: 2`），同時 X 錯誤 `BadDrawable`（GLX pixmap），串流客戶端視窗無法建立，畫面根本沒起來。
- 環境因素：Thor 為 ARM64，Steam 經 FEX x86 模擬運行並使用軟體 GL。Valve 公開表示 Steam for Linux 不支援 ARM 硬體 [5]（二手報導，未由 Valve 官方文件直接驗證，標記為未完全驗證）。
- 已嘗試：影像品質改「快速」低頻寬；視窗化與 720p 解析度限制重試仍同樣 BadDrawable 失敗。
- 結論：此路徑在目前 ARM64+FEX+軟體 GL 組合下不可行；改用已驗證通的 OSC 控制路徑（第 3 節），畫面觀察以截圖為主。

## 6. Neuro-sama 管線學習（學管線，不學人格與聲音）

公開資料顯示 Neuro-sama 由 Vedal 創作，核心為 LLM 回應 + TTS + avatar 表演，低延遲、雙層過濾、字幕同步；模型由 Live2D 演進至 2025 年底 3D 模型並曾在 VRChat 使用；Vedal 未公開語音模型做法 [6][7]。

套用到本地 AI 的安全改進：
- 優先佇列：麥克風 > 文字 > 主動說話；被打斷立刻停並接新話題。
- 情緒標籤固定對照表情，每句最多一個，標籤不進字幕與語音。
- 雙層過濾：關鍵字層 + 人格層溫柔拒絕。
- 主動導演：閒置觸發、冷卻時間、看時機（忙/累/深夜少打擾）。
- 記憶誠實：只用真記憶，不假裝記得。
- 五階段路線：延遲 → 記憶 → 主動導演 → 眼睛/VRChat 身體 → 節目能力，每週固定評測。

未驗證（社群說法，不可當事實）：其 TTS 具體產品與音高參數、自訂模型規格、VRChat 精確控制方式、唱歌模型架構，皆未由創作者證實。

## 7. 下一步

1. 說話進 VRChat：本地 TTS → 虛擬麥克風 → VRChat 語音。
2. 聽話：VRChat 語音/眼鏡麥克風 → ASR → 模型回覆 → 聊天框+語音橋接常駐。
3. 表情與手勢 OSC 視覺驗證。
4. 自有 avatar 上傳（需信任等級達標）與 AI 身分標示、在場監督。
5. 延遲與記憶評測量化（p50/p95、固定題組）。

## 參考來源

[1] VRChat Controls（官方 Wiki）：https://wiki.vrchat.com/index.php?title=Controls&oldid=23745
[2] VRChat 操作：桌面模式鍵盤、手勢與按鍵：https://keymap.io/zh-tw/controls/vrchat/
[3] Action Menu（VRChat Wiki）：https://wiki.vrchat.com/index.php?title=Action_Menu&direction=next&oldid=2497
[4] VRChat 官方文件 OSC as Input Controller：https://docs.vrchat.com/docs/osc-as-input-controller
[5] Valve ARM Linux 支援狀態（二手報導，未完全驗證）：https://www.metaversewatcher.io/valve-steam-arm-linux-unsupported-steam-frame-fex-code-cache-october-5/
[6] Neuro-sama（Wikipedia）：https://en.wikipedia.org/wiki/Neuro-sama
[7] AI VTuber 管線分析：https://getkyndred.com/blog/ai-vtuber
