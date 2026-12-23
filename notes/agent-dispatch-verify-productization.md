# agent-dispatch-verify 產品化計畫（2026-12-23）

> Location 選定：最小自動化先做這個，目標是可展示、可變現。
> 本批只做計畫與草稿，**不發布 PyPI、不推 GitHub**，等他確認。

## 一、現況盤點

- 套件：`agent_dispatch_verify-0.1.0` wheel＋sdist，twine check 過、乾淨 venv 安裝過、範例 5/5。
- 結構：`src/agent_dispatch_verify/`（cli / spec / verify / report），零依賴，Python 3.10+，MIT。
- 已有文件：README、docs/case-study.md（2/5→5/5）、docs/protocol.md、examples/tasks.json、tests/test_verify.py（7/7）。
- GitHub：https://github.com/mcyy23633/agent-dispatch-verify（已建、已 pin），workflows publish-pypi.yml / release.yml 已就位。
- PyPI：帳號已註冊、email 已驗證，停在 2FA；他說「等東西真的有份量再做」——本計畫就是把份量做出來。

## 二、定位

一句話：**「回覆不是證據，檔案才是。」** 多代理人系統的檔案式驗收與交付率量測工具。

- 不是又一個 agent 框架，不跟 LangGraph / CrewAI / AutoGen 競爭執行層。
- 佔的是「驗收層」：不管你用什麼框架派工，最後用這個工具檢查檔案真的交付了沒。
- 差異化：真實五代理人團隊量測數據（訓練輪 5/5、真實任務輪內容合格 2/5），不是 demo 數字。

## 三、目標使用者

1. **多代理人開發者**：跑 OpenClaw / 本地模型團隊，遇到假 DONE、工具呼叫變文字的人。
2. **AI 研究者**：需要交付率、失敗分類這種可寫進論文的量測方法。
3. **小團隊/顧問**：幫客戶導入 agent，需要驗收報告證明效果。

## 四、功能清單

### 已有（0.1.0）
- JSON 任務規格：agent、prompt、output、min_bytes、must_contain、sha256、claimed_done、elapsed_s、failure。
- 檔案式驗收：存在、大小、必含字串、雜湊。
- 失敗分類：delivered / false_completion / missing_output / empty_output / content_mismatch / timeout / quota / permission / foreground / script_error / unknown。
- 交付率（每輪、每 agent）、耗時、Markdown＋JSON 報告。
- 安全設計：規格只用 agent 名字，金鑰永不進任務檔。

### 產品化要補（0.2.0 目標）
1. **多步驟任務驗證**：write A → read A → write B → verify B（README roadmap 已列）。
2. **輪次比較**：round-over-round 交付率變化、回歸警示（同一 agent 從 delivered 變 false_completion 要標紅）。
3. **內容品質檢查擴充**：must_not_contain（抓過時內容/捏造關鍵字）、regex 檢查、JSON schema 檢查。
4. **CLI 體驗**：`init` 產生範例規格、`--watch` 等檔案出現再驗、`--fail-under 0.8` 給 CI 用 exit code。
5. **報告圖表**：交付率趨勢 ASCII/HTML 小圖，報告可直接貼進研究筆記。
6. **Adapter 範例**：OpenClaw、subprocess agent、HTTP agent 各一份接法文件（不綁死框架）。

### 之後（0.3.0+）
- 背景視窗協定檢查、前景焦點偵測整合。
- 歷史資料庫（SQLite）存每輪結果，產長期趨勢。

## 五、文件／範例／測試缺口

| 缺口 | 現況 | 要補 |
|---|---|---|
| README | 有，但偏技術說明 | 改成產品式：痛點開頭、30 秒上手、真實數字、截圖/輸出範例（草稿已備） |
| 真實案例 | case-study 是訓練輪 2/5→5/5 | 補 real1 真實任務輪：正確檔名 3/5、內容合格 2/5（範例已備） |
| 範例 | examples/ 只有成功輪 | 加失敗輪範例（false_completion、檔名錯、內容捏造） |
| 測試 | test_verify.py 7 個 | 補 CLI 測試、報告格式測試、邊界（空檔、雜湊不符、must_not_contain） |
| 文件 | protocol + case-study | 加 quickstart 影片/GIF、FAQ、CHANGELOG、CONTRIBUTING |
| 中文版 | 無 | README.zh-TW.md（台灣社群是第一批使用者） |

## 六、發布步驟（等他點頭才執行）

1. 他完成 PyPI 2FA（recovery code＋authenticator，只有他能做）。
2. PyPI 設定 Trusted Publishing：project `agent-dispatch-verify`、owner `mcyy23633`、repo `agent-dispatch-verify`、workflow `publish-pypi.yml`、environment `pypi`。
3. 推 0.2.0 內容到 GitHub（README、範例、測試、CHANGELOG）。
4. 打 tag `v0.2.0`，Actions 自動建置、檢查、發布 PyPI＋GitHub Release 附 wheel。
5. 發布後驗證：乾淨環境 `pip install agent-dispatch-verify` 跑範例。
6. 宣傳：GitHub README、ai-research 研究筆記連結、台灣 AI 社群貼文（他自己發）。

## 七、變現路徑

1. **贊助（最先）**：GitHub Sponsors / Buy Me a Coffee 連結放 README。門檻低，驗證有沒有人願意付錢。
2. **顧問（中期）**：幫小團隊導入多代理人派工＋驗收，用這個工具出交付率報告。他的醫院＋本地龍蝦實戰經驗是賣點。
3. **企業版（後期）**：歷史資料庫、團隊儀表板、私有部署、支援合約。等開源版有使用者再做，不先投入。
4. **內容變現**：量測方法寫成論文/部落格，帶流量回工具和顧問。

原則：開源版永遠免費好用，變現靠服務和進階功能，不靠鎖功能。

## 八、時程（建議）

| 週 | 工作 | 產出 |
|---|---|---|
| 第 1 週 | README 改版、real1 範例、失敗輪範例、中文 README | 文件齊全 |
| 第 2 週 | 0.2.0 功能：must_not_contain、輪次比較、CI exit code、測試補齊 | 可發布版本 |
| 第 3 週 | 他完成 2FA＋Trusted Publishing，打 tag 發布，驗證安裝 | PyPI 上架 |
| 第 4 週 | 宣傳貼文、贊助連結、收集第一批回饋 | 第一批使用者 |

節奏配合他的身體和工作，不趕；每週一步，做完驗收再下一步。

## 九、需要他決定的事

1. README 草稿方向對不對（痛點開頭 vs 技術開頭）。
2. 0.2.0 功能優先序：多步驟、輪次比較、內容檢查，先做哪個。
3. 贊助管道：GitHub Sponsors 要申請，還是先用現有收款方式。
4. PyPI 2FA 什麼時候做（發布前置，只有他能做）。
5. 中文 README 要不要、宣傳貼文他自己發的範圍。
