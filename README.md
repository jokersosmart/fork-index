# Fork Index

把 `jokersosmart` 底下 197 個 fork 變成一份查得到的工具目錄：每個 fork 都有一句「它是什麼、什麼時候該用它」，並依主題分成 12 類、依處置建議分成四級（核心／參考／可轉星／釋放）。

fork 清單本身在 GitHub 上只有一個用途——**藏東西**。按時間排序、只有名字、沒有筆記，於是你每次看到「這個好像以後用得上」就 fork 一次，卻永遠不會再點開第二次。這份索引的目標不是讓 fork 變漂亮，而是讓「以後用得上」有一個明確的定義：**知道在什麼情境下打開它，並在打開時知道第一步要做什麼**。

![累積 fork 數量與處置分布](docs/overview.png)

## 診斷：問題不在數量，在於它們只是書籤

盤點 197 個 fork 之後，有四件事值得先說清楚：

**一、幾乎沒有 fork 是真的 fork。** 197 個裡面有 192 個與上游零差異（`ahead_by = 0`），代表你從未在上面寫過一行程式。唯一的例外是 `TokenUsageInsights`（+1 commit）。也就是說，fork 對你目前的意義約等於「按了 star 但更難找」。

**二、累積速度遠高於消化速度。** 2026 年 12 月前 7 天就新增 50 個，11 月 26 個，8 月 28 個。這不是壞事——它代表你資訊吸收的速度很快——但代價是清單越長、回頭找的成本越高，最後的結果就是全部都不看。

**三、已經開始出現失效與重複。** 2 個 repo 被 DMCA 下架（`VIctory`、`xcl`）、1 個上游已停更超過一年、2 個上游已退役或遷移（`video-autopilot-kit`、`resume-skills`）。另外有 6 個名字長得像 `agent-skills`、`agent-skills-1`、`agent-skills-2`、`skills`、`skills-1`、`skills-2`，因為 GitHub 在重名時自動加後綴——這正是「沒有索引」的症狀。

**四、主題其實高度集中。** 62 個集中在 agent skills 與 coding agent 周邊，36 個在內容生產（影片、設計、簡報），12 個在寫作與社群。這代表分類是可行的，而且分完之後你會看到一條很清楚的線：**你在為「用 AI 做事」累積工具箱**。

<!-- INDEX:BEGIN -->

## 儀表板

| 指標 | 數值 |
| --- | --- |
| Fork 總數 | 197 |
| 與上游零差異（純書籤） | 192 |
| 有自有改動 | 1 |
| 本月新增 | 51 |
| 已失效（DMCA／無法存取） | 2 |
| 上游星數中位數 | 6.5k |
| 上游已停更超過一年 | 1 |

最後同步：2026-12-09

## 分類總覽

| 分類 | 數量 | 核心 | 範圍 |
| --- | ---: | ---: | --- |
| Agent 技能與框架 | 32 | 6 | Skill 包、方法論、代理團隊與規格驅動開發 |
| Coding Agent 執行環境 | 30 | 0 | harness、CLI 代理、多模型路由、用量監控、審查介面 |
| 記憶、上下文與程式碼理解 | 13 | 2 | 持久記憶、壓縮、程式碼知識圖、RAG |
| 文件、知識庫與筆記 | 7 | 1 | 文件解析、OCR、RAG 平台、筆記與知識庫 |
| 設計、圖表與簡報 | 16 | 2 | 架構圖、簡報、UI/UX 與視覺設計 |
| 影片、動態與語音 | 20 | 1 | 影片生成與剪輯、動態設計、語音、字幕 |
| 瀏覽器、抓取與資料蒐集 | 12 | 3 | 瀏覽器自動化、爬取、社群資料研究 |
| 寫作、行銷與社群 | 12 | 1 | 文案、SEO、去 AI 味、社群發文 |
| 開發環境與工程工具 | 15 | 0 | Git、WSL、代理、金流、Google Workspace、試算表 |
| 安全、審查與品質 | 10 | 0 | 安全稽核、紅隊、程式碼審查、完成度驗證 |
| 學習資源與清單 | 14 | 0 | 課程、路線圖、awesome 清單 |
| 生活與實驗性小工具 | 14 | 0 | 桌面小工具、生活自動化、實驗性專案 |
| 已失效 | 2 | 0 | DMCA 下架或無法存取 |

## 核心清單：本季要真的跑一次

每個核心項目都有一張卡：一句話、兩個決策問題、它在哪一層、起手式與風險。卡表見 [docs/cards](docs/cards/README.md)。

| 專案 | 用途 | 上游 | 星 |
| --- | --- | --- | ---: |
| [grill_me_skills](docs/cards/04-grill-me-skills.md) <sub>卡 04</sub> | Matt Pocock 的實戰 skills，直接可搬的 .agents 目錄 | [mattpocock/skills](https://github.com/mattpocock/skills) | 343.2k |
| [superpowers](docs/cards/03-superpowers.md) <sub>卡 03</sub> | 最完整的 agent skills 框架與軟體開發方法論 | [obra/superpowers](https://github.com/obra/superpowers) | 335.2k |
| [firecrawl](docs/cards/09-firecrawl.md) <sub>卡 09</sub> | 把網頁轉成 agent 可用資料的抓取基礎設施 | [firecrawl/firecrawl](https://github.com/firecrawl/firecrawl) | 218.5k |
| [skills-1](docs/cards/02-skills-1.md) <sub>卡 02</sub> | Anthropic 官方 Agent Skills 範例，寫自訂 skill 的教科書 | [anthropics/skills](https://github.com/anthropics/skills) | 206.1k |
| [Markitdown](docs/cards/10-markitdown.md) <sub>卡 10</sub> | 微軟文件轉 Markdown，處理資料的第一步 | [microsoft/markitdown](https://github.com/microsoft/markitdown) | 200.5k |
| [claude-mem](docs/cards/11-claude-mem.md) <sub>卡 11</sub> | 跨 session 持久記憶，自動擷取、壓縮、注入 | [thedotmack/claude-mem](https://github.com/thedotmack/claude-mem) | 122.3k |
| [Agent-Reach](docs/cards/07-agent-reach.md) <sub>卡 07</sub> | 一個 CLI 讀寫 X／Reddit／YT／GitHub／小紅書，免 API 費 | [Panniantong/Agent-Reach](https://github.com/Panniantong/Agent-Reach) | 118.9k |
| [hyperframes](docs/cards/13-hyperframes.md) <sub>卡 13</sub> | HTML→影片框架，Manus 的 HTML 影片技能就靠它 | [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) | 97.7k |
| [ppt-master](docs/cards/14-ppt-master.md) <sub>卡 14</sub> | 文件或主題轉成原生 PowerPoint（形狀／轉場／動畫） | [hugohe3/ppt-master](https://github.com/hugohe3/ppt-master) | 83.4k |
| [headroom](docs/cards/12-headroom.md) <sub>卡 12</sub> | 送進 LLM 前壓縮工具輸出／日誌／RAG，省約 20% token | [headroomlabs-ai/headroom](https://github.com/headroomlabs-ai/headroom) | 81.8k |
| [agent-browser](docs/cards/08-agent-browser.md) <sub>卡 08</sub> | Vercel 的瀏覽器自動化 CLI，給 agent 用 | [vercel-labs/agent-browser](https://github.com/vercel-labs/agent-browser) | 55.9k |
| [skills-2](docs/cards/01-skills-2.md) <sub>卡 01</sub> | npx skills 安裝器，管理與安裝所有 skill 的入口 | [vercel-labs/skills](https://github.com/vercel-labs/skills) | 42.9k |
| [agent-skills-2](docs/cards/05-agent-skills-2.md) <sub>卡 05</sub> | Vercel 官方 skills 集，前端場景最直接 | [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) | 35.7k |
| [anatomy](docs/cards/16-anatomy.md) <sub>卡 16</sub> | 等角機械／系統插畫 skill（SVG＋可選 3D） | [wheresryan22/anatomy](https://github.com/wheresryan22/anatomy) | 30.9k |
| [baoyu-skills](docs/cards/06-baoyu-skills.md) <sub>卡 06</sub> | 保哥系繁中 skills 集，語境最貼近你 | [JimLiu/baoyu-skills](https://github.com/JimLiu/baoyu-skills) | 28.3k |
| [speak-human-tw](docs/cards/15-speak-human-tw.md) <sub>卡 15</sub> | 繁中去 AI 味改寫，抓 38 種 AI 寫作痕跡 | [Raymondhou0917/speak-human-tw](https://github.com/Raymondhou0917/speak-human-tw) | 1.3k |

> 完整 197 筆清單見 [docs/CATALOG.md](docs/CATALOG.md)；可搜尋儀表板見 [docs/index.html](docs/index.html)。
<!-- INDEX:END -->

## 怎麼用這份索引

**找工具（最常用）。** 打開 [可搜尋儀表板](docs/index.html)，用關鍵字或分類篩選。例如要「把文件轉成簡報」就搜 `簡報`，會直接看到 `ppt-master`；要「抓社群資料」就篩「瀏覽器、抓取與資料蒐集」，會看到 `Agent-Reach`、`firecrawl`、`chrome-devtools-mcp`。

![儀表板](docs/dashboard.png)

**本季試用。** 「核心清單」是 16 個最值得現在動手、且彼此不重複的專案。不要一次全裝，一週挑一個，跑完再決定留或刪。

**卡住的時候。** 不知道該打開哪一個，看 [使用手冊](docs/PLAYBOOK.md)：它用「產出流程」與「症狀」兩種方向反查工具，比依分類翻找快得多。找到之後，再開對應的 [工具卡](docs/cards/README.md)——每張卡都有兩個決策問題、它在哪一層、起手式與風險。

**清理。** 「可轉星」的 54 個是零改動且非必要的書籤，刪掉 fork 不損失任何東西（索引這裡仍有記錄），之後真要用再按 star。「釋放」的 7 個是失效、遷移或空殼，建議直接刪。

## 情境速查：我要做 X，該開哪一個

索引如果只能「依名字查」，用到的機率還是不高。真正會發生的情況是：你正在做某件事，卡住了，才想起「我好像有存過什麼」。所以這裡反過來寫——從意圖找工具。

| 我現在想做的事 | 開這個 | 為什麼是它 |
| --- | --- | --- |
| 把文件或一個主題做成簡報 | `ppt-master` | 直接輸出原生 PPTX，形狀與動畫都保留，不是截圖拼貼 |
| 把一份 HTML／簡報變成影片 | `hyperframes` | HTML 即影片的框架，時間軸與字卡都可用程式控制 |
| 做數學或演算法的解說動畫 | `manim` | 3Blue1Brown 那套，適合逐步推導 |
| 抓網頁、論壇或社群內容進工作流 | `firecrawl`、`Agent-Reach` | 前者是抓取基礎設施，後者一個 CLI 打通 X／Reddit／YouTube／小紅書 |
| 讓 agent 自己開瀏覽器操作網站 | `agent-browser`、`chrome-devtools-mcp` | 前者給 agent 用，後者能看 console 與網路請求來除錯 |
| 把 PDF／Word／Excel 變成可處理的文字 | `Markitdown`、`liteparse` | 轉 Markdown 是後續所有處理的第一步 |
| 讓 AI 記住跨 session 的上下文 | `claude-mem`、`codebase-memory-mcp` | 自動擷取、壓縮、下次自動注入 |
| token 燒太快、context 一下就滿 | `headroom`、`caveman` | 送進模型前先壓縮工具輸出與日誌 |
| 中文寫出來一股 AI 味 | `speak-human-tw`、`zh-tw-writing`、`humanizer` | 繁中兩套抓不同痕跡，英文用 humanizer |
| 寫一個自己的 agent skill | `skills-1`、`baoyu-skills` | 前者是官方範例的教科書，後者是繁中語境的實例 |
| 管理、安裝、更新各種 skill | `skills-2` | `npx skills` 是這整批 skill 的套件管理器 |
| 從想法長出規格再長出程式 | `spectra-app`、`BMAD-METHOD` | 規格驅動開發，對應你在 VS Code 用 spec-kit 的流程 |
| 畫架構圖或把程式碼變成一張圖 | `archify`、`blueprint`、`graphify` | 依序是：概念圖、技術棧圖、程式碼知識圖 |
| 稽核安全性或找漏洞 | `security-audit-skill`、`skills-security` | Cloudflare 與 Trail of Bits 的實務流程 |
| 送資料給 AI 前先去掉個資 | `pii-guard` | 繁中姓名、地址、身分證字號的可逆脫敏 |
| 找回上個月跟 AI 聊過的那段話 | `history-find` | 用模糊印象搜，不需要關鍵字 |

## 本季試用進度

16 個核心專案，一週一個。規則很簡單：**跑不起來或想不到用途，就降級成「可轉星」**，不要讓它繼續掛在清單上假裝有用。

- [ ] `skills-2` — 裝好 `npx skills`，列出可安裝的 skill
- [ ] `skills-1` — 讀官方範例，挑一個改成自己的
- [ ] `superpowers` — 跑一次它的工作流程，比較與現有習慣的差異
- [ ] `grill_me_skills` — 把其中一個 skill 搬進自己的工作目錄
- [ ] `agent-skills-2` — 試一個前端場景的 skill
- [ ] `baoyu-skills` — 找一個繁中語境的 skill 直接用
- [ ] `Agent-Reach` — 抓一則社群貼文進工作流
- [ ] `agent-browser` — 讓 agent 完成一次需要登入的網頁操作
- [ ] `firecrawl` — 把一個網站抓成乾淨的 Markdown
- [ ] `Markitdown` — 把手上最麻煩的一份文件轉成 Markdown
- [ ] `claude-mem` — 讓它記住一個跨 session 的專案背景
- [ ] `headroom` — 量一次壓縮前後的 token 差異
- [ ] `hyperframes` — 做一支 15 秒的 HTML 影片
- [ ] `ppt-master` — 把一份既有文件轉成 PPTX
- [ ] `speak-human-tw` — 拿自己寫的一段文字做去 AI 味測試
- [ ] `anatomy` — 產一張等角插畫當作文章配圖

## 維護流程

這份索引是活的，靠 `scripts/sync.py` 重新產生。流程刻意做得很短，因為太麻煩的維護一定會停：

1. **每次 fork 新專案後**，在 `data/curation.json` 補一行：`"repo-name": ["分類代號", "處置", "一句話用途"]`。這一步是唯一的手工，也是整份索引的價值來源。
2. **每月一次**（或想到時）執行 `python3 scripts/sync.py`，它會重新抓星數、上游狀態、是否有自有改動，並重寫 README 儀表板、`docs/CATALOG.md`、`data/forks.csv` 與儀表板。
3. **腳本會提醒漏網之魚**：新 fork 若沒登錄分類，會在 README 出現「待分類」勾選清單。

如果要全自動，倉庫已附 `.github/workflows/sync.yml`，每月 1 號自動同步並 commit。

**判斷新 fork 該不該留，用這個 7 天規則：** fork 之後 7 天內沒有實際打開、複製或跑過，那它就不是工具，是願望。直接歸到「可轉星」，把 star 當備忘、把這份索引當搜尋引擎。


## 檔案結構

| 路徑 | 內容 |
| --- | --- |
| `README.md` | 診斷、使用方式、儀表板與核心清單（儀表板區塊由腳本產生） |
| `docs/cards/` | 16 張核心工具卡：決策問題、分層做法、起手式、風險 |
| `docs/PLAYBOOK.md` | 使用手冊：五條產線、觸發表、內容卡片範本 |
| `docs/CATALOG.md` | 197 筆完整清單，依 12 類排列，含上游、星數、語言、加入日期、自有改動 |
| `data/curation.json` | **唯一需要手工維護的檔案**：分類、處置、一句話用途 |
| `data/forks.json` | 同步後的完整原始資料（機器可讀） |
| `data/forks.csv` | 同資料的表格版，可直接丟進 Excel／Notion／Sheets |
| `docs/index.html` | 單檔儀表板，可搜尋、可篩選；同時是 GitHub Pages 的首頁 |
| `scripts/sync.py` | 同步與產生器；`--offline` 可只用現有資料重生 |
| `scripts/template.html` | 儀表板模板 |
| `scripts/chart.py` | 產生 `docs/overview.png` 統計圖 |
| `scripts/prune.sh` | 列出可清理的 fork（預設只印指令，不執行） |
| `.github/workflows/sync.yml` | 每月自動同步（需設定 `FORK_SYNC_TOKEN`） |
| `.github/workflows/pages.yml` | 把 `docs/` 部署成 GitHub Pages |

## 分類與處置的定義

**分類**：A 技能與框架／B Coding Agent 執行環境／C 記憶與程式碼理解／D 文件與知識庫／E 設計與簡報／F 影片動態與語音／G 瀏覽器與資料蒐集／H 寫作行銷與社群／I 開發環境與工程工具／J 安全與品質／K 學習資源／L 生活與小工具。

**處置**：

| 處置 | 定義 | 建議動作 |
| --- | --- | --- |
| 核心 | 本季就該跑一次，且與其他核心項目不重複 | 一週一個，跑完決定留或刪 |
| 參考 | 情境明確但不急 | 保留 fork，需要時從索引點進來 |
| 可轉星 | 與上游零差異、非必要 | 刪 fork 改 star，索引仍留有記錄 |
| 釋放 | 失效、已遷移、空殼 | 直接刪除 |
