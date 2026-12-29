# Jetson AGX Thor DisplayPort 無輸出：DCE、DP0 TMDS 與 QSPI 修復路線

日期：2026-12-29

這篇整理 Jetson AGX Thor 在 JetPack 7.2 / L4T R39.2.x 上
DisplayPort（DP）無輸出的故障判定，以及它對穿戴式人形 AI
顯示鏈路的影響。重點不是「線材壞了」，而是把已證明正常的
部分、故障所在層級、官方修復方式與尚未驗證的部分分開。

## 1. 現象：先分清楚哪一段是好的

| 測試組合 | 結果 | 能推論什麼 |
| --- | --- | --- |
| DP 轉接鏈路接桌機 DP 輸出，再接 XREAL One Pro | 眼鏡有畫面 | 轉接鏈路與眼鏡顯示本身可工作 |
| 同一條轉接鏈路接 Thor DP 輸出 | Thor 端 DP 顯示 disconnected、無畫面 | 問題縮小到 Thor DP 輸出路徑 |
| Thor HDMI 接一般螢幕 | 1920×1080 正常 | Thor 系統、桌面與 HDMI 路徑可工作 |
| Thor USB-C 直接接眼鏡 | 無 DP Alt Mode 顯示 | 不能把 Thor USB-C 當顯示輸出用，必須走 DP |

這個對照排除了「眼鏡壞了」與「整台 Thor 沒開機」兩種解釋：
壞的不是顯示終端，而是 Thor 這一側的 DP 顯示路徑。

## 2. 為什麼 HDMI 正常、DP 卻全滅

NVIDIA 開發者論壇的同型故障回報指出，Thor 的兩種輸出走的
不是同一條路：

- **HDMI** 來自 PCIe GPU 的顯示引擎（`card1` / `nvidia`）。
- **DP** 來自 SoC 顯示引擎 DCE（`card2` / `nv_platform`）。

當 DCE 這一側起不來時，就會出現一組特徵症狀：DP 連接器
一直是 disconnected、沒有任何可用模式（modes），核心日誌
反覆出現 DCE RPC 控制呼叫逾時
（`NVRM_RPC_DCE: Failed RM ctrl call ... NV_ERR_TIMEOUT`）。
該回報也確認此現象可在乾淨的官方 JetPack 7.2 安裝上重現，
不是某一份自製映像檔特有的問題。

來源：
[AGX Thor / JetPack 7.2 (R39.2.0): DisplayPort outputs dead](https://forums.developer.nvidia.com/t/agx-thor-jetpack-7-2-r39-2-0-displayport-outputs-dead-framebuffer-0-0-carveout-is-empty-reproduces-on-a-clean-official-install/382086)

## 3. 官方定位的根因：DP0 TMDS 設定缺項

NVIDIA 工程人員在同一討論串後段給出定位結果：顯示設定中
**缺少 DP0 的 TMDS 項目**（missing DP0 TMDS entry）。
把該項目補回後，在他們的重現環境中，兩種情境都恢復：

1. 開機前就接好線：開機後直接有畫面。
2. 開機後才插線（hot-plug）：插上後有畫面。

回報者用被動式 DP 轉 HDMI 線實測修復後的 DTB，結果同樣是
開機前接線與熱插拔都顯示 1920×1080。NVIDIA 並表示這個
DCB 修改會納入未來的 JetPack 版本。

來源：
[同一討論串第 2 頁（根因與修復方式）](https://forums.developer.nvidia.com/t/agx-thor-jetpack-7-2-r39-2-0-displayport-outputs-dead-framebuffer-0-0-carveout-is-empty-reproduces-on-a-clean-official-install/382086?page=2)

## 4. 修復方式：QSPI-only 燒錄，不動 NVMe

官方給的修法不是重灌系統，而是只更新開機韌體那一層：

1. 在 Ubuntu 主機的 R39.2.1 `Linux_for_Tegra` 目錄放入修復用的
   DCB DTSI 檔案，保留 BSP 原始韌體。
2. 把修復內容併入 kernel DTB 與 DCE DTB（先備份原檔）。
3. Thor 進 Force Recovery Mode，執行 QSPI-only 燒錄：
   `tools/kernel_flash/l4t_initrd_flash.sh --qspi-only jetson-agx-thor-devkit internal`
4. 燒錄完成按 RESET，分別測「開機前接線」與「開機後插線」。

關鍵差異：`--qspi-only` 只重寫 DCE/QSPI 韌體，**不重寫 NVMe**，
所以已安裝的系統、模型與資料不受影響。這和整機重刷
（full flash）是完全不同風險等級的操作。

## 5. 對穿戴式人形 AI 的意義

這台 Thor 的角色是人形 AI／外骨骼的本地運算核心，
XREAL One Pro 是穿戴者的顯示與感測介面。顯示鏈路的
判定因此直接影響三件事：

| 面向 | DP 修好前 | DP 修好後（待驗收） |
| --- | --- | --- |
| 眼鏡顯示 | 只能靠桌機輸出，Thor 無法獨立供畫面 | Thor 可直接供畫面給眼鏡 |
| 獨立運作 | 離開桌機就沒有穿戴顯示 | 外骨骼／人形模式可自帶顯示 |
| 聲音路徑 | 眼鏡喇叭與顯示同時走通尚未成立 | 需再驗顯示＋喇叭同時輸出 |

也就是說，QSPI 修 DP 是「Thor 能不能獨立當大腦」的
關鍵路徑，而不是單純的螢幕相容性問題。

## 6. 尚未驗證的部分（不能先講成成功）

- 官方實測用的是**被動式 DP 轉 HDMI 線接螢幕**；
  本計畫用的是 **DP 轉 USB-C 轉接鏈路接眼鏡**，
  兩條鏈路不同，修復是否同樣有效必須實測。
- 眼鏡**顯示與喇叭同時**輸出尚未通過。
- 修復後需連續三次完整重新開機都正常，才算穩定，
  不能只看第一次開機有畫面。
- 多螢幕同時輸出在 R39.2.1 仍有已知限制：
  NVIDIA 表示 2–3 個顯示器同時運作可靠，
  4 個顯示器有閃爍／黑畫面問題且尚無修復時間。
  來源：
  [Jetson AGX Thor concurrent multi-display capability](https://forums.developer.nvidia.com/t/jetson-agx-thor-confirmation-on-concurrent-multi-display-capability-can-all-4x-shared-dp-hdmi-ports-be-driven-simultaneously/386446)

## 7. 驗收清單

依序執行，全部通過才算這條顯示鏈路完成：

1. QSPI-only 燒錄完成，NVMe 系統與資料完好。
2. 開機前接好眼鏡：開機後眼鏡有畫面。
3. 開機後才插眼鏡：熱插拔後眼鏡有畫面。
4. 眼鏡顯示與喇叭同時工作（畫面＋聲音一起測）。
5. 連續三次完整重新開機，重複第 2–4 項都正常。
6. HDMI 螢幕輸出不受修復影響，仍可正常使用。

## 8. 結論

- 已證明正常：眼鏡、轉接鏈路、Thor HDMI、Thor 系統本身。
- 故障所在：Thor DP／DCE 顯示路徑，官方定位為
  DP0 TMDS 設定缺項。
- 修復路線：QSPI-only 燒錄修復 DTB，不動 NVMe；
  未來 JetPack 版本會內建此修改。
- 還沒證明：修復對 DP 轉 USB-C 眼鏡鏈路是否有效、
  顯示＋聲音同時輸出、三次重開機穩定性。
