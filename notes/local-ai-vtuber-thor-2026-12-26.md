# 本地 AI VTuber 升級與延遲優化（Jetson AGX Thor）

日期：2026-12-26。作者稱呼：Location。

## 本地愛花醬升級

- 長期記憶檔啟動注入 system prompt；行為規則：閒聊短句、要求詳細才列點、工具失敗如實回報。
- MCP 新增 remember/recall，共 9 工具；temperature 1.0→0.7；對話截斷最近 40 則。
- 實測：記憶問答正確；工具 system_status 成功。LLM 直連約 0.68 秒，完整語音鏈瓶頸在網路 TTS 逐句合成。
- 模型選項（未下載、未驗證）：qwen2.5:32b、nemotron-3-nano:30b。後續需 A/B 測中文、工具、速度。

## 延遲與動作卡頓優化

- 原因：瀏覽器 3D 頁重複渲染迴圈、全解析度、抗鋸齒；同時其他桌面程式搶 CPU。
- 修法：鎖 30 FPS、pixel ratio 上限 1、關抗鋸齒、移除重複迴圈、背景不渲染；context 32768→8192；句子分割改 regex；TTS 快取常用句。
- 量測：瀏覽器 CPU 約 183%→54%；首音 5.58 秒→0.36 秒（快取句），新句完整約 2.08 秒。
- 未驗證：真人聽感與動作流暢度；其他重程式開啟時仍搶 CPU。

## Neuro-sama 設計借鑑（學管線，不學人格/聲音）

公開資料顯示 Neuro-sama 由 Vedal 創作，LLM 對話結合動畫化身與 TTS，低延遲支援快速對話；Vedal 未公開語音模型細節 [1]。社群分析指出管線包含輸入過濾、LLM、情緒標籤、TTS、Live2D 動畫與 OBS 輸出，目標低於 1 秒 [2]；其中 2B 參數與 Azure Ashley 音調等說法屬社群說法，未經官方證實，標記為未驗證。

已套用：麥克風優先佇列、情緒標籤對照修正、關鍵字+模型雙層過濾、字幕去除標籤、第一句短回應、閒置主動關心（冷卻機制）、聊天與工具分開。實測問候回覆、語音、情緒與字幕正常；過濾函數正常句通過、粗話攔截。未驗證：真人麥克風聽感、閒置觸發完整週期。

## Quest 2 與 Thor

Linux 上 Quest 可透過 WiVRn，或 Steam Link/ALVR 搭配 SteamVR 串流 [3][4]。但 Thor 為 ARM64，套件與驅動多以 x86 為主；VRChat 綁定 SteamVR/OpenVR 路線的相容性風險高 [5]。結論：未實測前不宣稱可直接接；建議 Quest 2 接 x86 主機跑 VR，Thor 擔任本地 AI 大腦橋接，或以 Quest 瀏覽器開啟本地 AI 頁面。

## Steam ARM64 繁體中文亂碼修復

- 原因：主機有 Noto Sans CJK TC，但 Steam 的 x86 模擬容器內只有 DejaVu，缺中文字型。
- 修法：複製 NotoSansCJK Regular/Bold 進容器與 Snap 字型目錄，加 fontconfig 別名（sans-serif、微軟正黑體→Noto Sans CJK TC），重啟原生 Steam。
- 實測：商店/收藏庫/社群等繁體中文正常可讀。未驗證：遊戲內中文、重開機或 Snap 更新後字型保留。

## 參考

[1] Neuro-sama, Wikipedia. https://en.wikipedia.org/wiki/Neuro-sama
[2] AI VTuber: How Believable AI Streamers Actually Work. https://getkyndred.com/blog/ai-vtuber
[3] VR on Linux: which headsets work and how to set them up. https://everyvr.net/blog/vr-on-linux
[4] Meta Quest 3 and 3S on Linux: how to play PC VR. https://everyvr.net/blog/quest-3-pc-vr-on-linux
[5] Wired Quest 2 VR on Linux. https://blog.pax.moe/wired-quest-2-vr-on-linux
