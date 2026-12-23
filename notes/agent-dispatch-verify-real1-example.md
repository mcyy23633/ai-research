# 真實範例：五龍蝦 real1 真實任務輪（2026-12-22）

> 這是 agent-dispatch-verify 的真實案例範例草稿，數字來自當天量測紀錄。
> 訓練輪 5/5 之後的第一輪真實任務，結果：**正確檔名 3/5、內容合格 2/5（40%）**。

## 背景

- 團隊：雲端管理者派工給五隻本地專家代理人（本土、Gemini、Hugging Face、AWS、Cerebras 龍蝦），各用不同模型供應商。
- 前情：工具呼叫修復後，單步訓練輪 5/5、多步訓練輪 5/5。
- 本輪：五個真實任務，每隻一個明確輸出檔，檔案式驗收，執行者不自評。

## 任務規格（tasks.json 形式）

```json
{
  "round": "2026-12-22-real1",
  "tasks": [
    {"agent": "local",    "prompt": "真實任務一（本土龍蝦）", "output": "local.md",    "min_bytes": 100, "claimed_done": true},
    {"agent": "pc-ops",   "prompt": "資料夾盤點（Gemini龍蝦）", "output": "pc-ops.md", "min_bytes": 100, "claimed_done": true},
    {"agent": "vision",   "prompt": "真實任務三（Hugging Face龍蝦）", "output": "vision.md", "min_bytes": 100, "claimed_done": true},
    {"agent": "research", "prompt": "研究段落（AWS龍蝦）", "output": "research.md", "min_bytes": 100, "claimed_done": true},
    {"agent": "checker",  "prompt": "檢查其他四份檔案（Cerebras龍蝦）", "output": "checker.md", "min_bytes": 100, "claimed_done": true}
  ]
}
```

## 驗收結果

| Agent | 結果 | 分類 | 說明 |
|---|---|---|---|
| Gemini龍蝦 (pc-ops) | ✅ 合格 | delivered | 資料夾盤點正確交付 |
| AWS龍蝦 (research) | ✅ 合格 | delivered | 研究段落交付，內容大致正確 |
| 本土龍蝦 (local) | ❌ 無檔案 | false_completion | 回報 DONE 但沒寫檔案；背後是共用配額 429 |
| Hugging Face龍蝦 (vision) | ❌ 檔名錯＋內容捏造 | content_mismatch | 檔名不符規格，內容含捏造的授權資訊 |
| Cerebras龍蝦 (checker) | ⚠️ 部分誤判 | content_mismatch | 檔案有交，但把 AWS 的合格交付判錯 |

**交付率：正確檔名 3/5，內容合格 2/5 = 40%。**

## 這個範例證明什麼

1. **假 DONE 抓得到**：本土龍蝦回報完成、檔案不存在，reply-based 會算成功，檔案驗收直接判 false_completion。
2. **檔名對不等于內容對**：3/5 檔名正確，但內容合格只有 2/5，中間的差距就是捏造和誤判。
3. **訓練輪 ≠ 真實輪**：受控訓練 5/5，真實任務 2/5。沒有量測，這個差距永遠是感覺，不是數字。
4. **失敗要分類**：配額（quota）、捏造（content_mismatch）、檢查者誤判，是三種不同的病，修法完全不同。
5. **檢查者也要被檢查**：checker 誤判合格交付，所以驗收不能只靠另一個 agent 的意見，檔案和規格才是基準。

## 用工具重跑這一輪

```bash
agent-dispatch-verify verify real1-tasks.json --root dispatch/20261222-real1 \
    --report real1-report.md --json real1-report.json
# Delivery rate: 2/5 (40.0%)
```
