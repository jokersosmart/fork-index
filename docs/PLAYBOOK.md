# 使用手冊：什麼時間點該打開哪一個

索引解決的是「我存了什麼」，這份手冊解決的是「什麼時候該想起它」。

## 核心觀念：用產出找工具，不要用工具找工具

工具清單最大的陷阱，是你打開清單、從上往下看，然後一個都想不到要用。因為工具是**手段**，而你的腦子裡裝的是**目的**——「下午要交一份簡報」、「這段影片要上字幕」、「這份 PDF 的表格要抓出來」。

所以正確的查詢方向永遠是：

```
我現在要產出什麼？→ 這個產出有哪幾個階段？→ 我卡在哪一階段？→ 那一階段有什麼工具？
```

反過來查（「我有什麼工具可以用？」）只會在你很有空的時候發生，而那時候你不需要它。

## 三問篩選：任何新任務的 30 秒

**第一問：產出是什麼？** 一份文件、一張圖、一支影片、一段程式、一個決策。講不出產出物，就還沒到選工具的時候。

**第二問：卡在哪一階段？** 蒐集、理解、產出、檢查、交付。同一條產線的不同階段，用的是完全不同的工具，選錯階段比選錯工具更浪費時間。

**第三問：有沒有現成的最小可行工具？** 先找「跑得起來」的，不要找「功能最完整」的。跑得起來才有下一步。

## 五條常見產線

### 一、研究與理解

| 階段 | 你要做的事 | 工具 | 起手式 |
| --- | --- | --- | --- |
| 蒐集 | 把散在各處的資料抓回來 | `firecrawl`、`Agent-Reach`、`agent-browser` | 網頁轉 Markdown 用 firecrawl；社群平台用 Agent-Reach；要登入或點擊的用 agent-browser |
| 整理 | 把 PDF、Word、Excel 變成可處理的文字 | `Markitdown`、`pdf-inspector`、`liteparse` | 先轉成 Markdown，後面所有處理都輕鬆 |
| 理解 | 看懂一份陌生程式碼或長文件 | `graphify`、`codegraph`、`Understand-Anything` | 把程式碼變成一張可以問的圖 |
| 留底 | 下次還要用同一批資料 | `weknora`、`AFFiNE`、`obsidian-skills` | 需要自架 RAG 才用 weknora，個人筆記用 AFFiNE 或 Obsidian |

### 二、簡報與圖表

| 階段 | 你要做的事 | 工具 | 起手式 |
| --- | --- | --- | --- |
| 想清楚結構 | 把想法畫成關係圖 | `archify`、`blueprint`、`drawio-skill` | 概念圖用 archify，技術棧圖用 blueprint，要可編輯的檔案用 drawio |
| 做版面 | 決定視覺風格 | `ui-ux-pro-max-skill`、`taste-skill`、`impeccable` | 要「好看」而不是「能看」時才需要 |
| 產出檔案 | 交出真正的 PPTX | `ppt-master`、`open-slide` | 要交給別人用 PowerPoint 開，選 ppt-master |
| 做配圖 | 需要插畫或示意圖 | `anatomy`、`Unlimited-SVG` | 等角機械插畫用 anatomy |

### 三、影片與語音

| 階段 | 你要做的事 | 工具 | 起手式 |
| --- | --- | --- | --- |
| 想腳本 | 把內容壓成 60 秒的敘事 | `video-explainer` | 給它一份文件，看它怎麼取捨 |
| 做畫面 | 用程式控制每一個影格 | `hyperframes`、`remotion-skills`、`manim` | HTML 即影片用 hyperframes，數學推導用 manim |
| 配聲音 | 旁白或字幕 | `voicebox`、`QwenASRMiniTool`、`LiveCaption` | 要複製特定聲音用 voicebox |
| 上字幕 | 把語音轉成時間軸 | `QwenASRMiniTool`、`claude-real-video` | 要先「看懂」影片內容再處理，用 claude-real-video |

### 四、程式開發

| 階段 | 你要做的事 | 工具 | 起手式 |
| --- | --- | --- | --- |
| 定規格 | 先寫清楚要做什麼 | `spectra-app`、`BMAD-METHOD`、`gggodlin-cc-harness` | 對應你在 VS Code 用 spec-kit 的習慣 |
| 寫程式 | 讓 agent 動手 | `superpowers`、`grill_me_skills`、`skills-2` | 先用 skills-2 把 skill 裝起來 |
| 審查 | 確認改動沒問題 | `gstack`、`open-code-review`、`herdr-reviewr` | 要看懂 diff 再送出 |
| 安全 | 上線前檢查 | `security-audit-skill`、`skills-security`、`pii-guard` | 涉及個資先跑 pii-guard |
| 交接 | 讓下一個人看得懂 | `codegraph`、`Trail-Code` | 團隊共享才需要 Trail-Code |

### 五、內容寫作與發布

| 階段 | 你要做的事 | 工具 | 起手式 |
| --- | --- | --- | --- |
| 找題目 | 確認有人在搜 | `seo-coach`、`marketingskills` | 先驗證需求再動筆 |
| 寫 | 產出初稿 | `baoyu-skills`、`marketingskills` | 依平台選語氣 |
| 改 | 去掉 AI 味 | `speak-human-tw`、`zh-tw-writing`、`humanizer` | 中文用前兩個，英文用 humanizer |
| 發 | 發到各平台 | `claude-skill-social-post`、`ithome-ironman-autopost` | 需要學你的語氣才用前者 |

## 觸發表：從症狀反查

比分類更好用的查法，是從你當下的不舒服找解方。

| 你現在的症狀 | 打開這個 | 為什麼 |
| --- | --- | --- |
| 對話越長越笨，前面講過的它忘了 | `claude-mem`、`headroom` | 前者做持久記憶，後者先把內容壓小 |
| token 用量突然爆掉 | `headroom`、`caveman`、`TokenUsageInsights` | 先量測，再壓縮 |
| agent 一直說「完成了」但檔案沒出現 | `execution-proofs`、`soplint` | 驗證產物是否真的存在 |
| 改了三個檔案，不知道有沒有改壞 | `gstack`、`herdr-reviewr` | 審查與 diff 檢視 |
| 同一件事每次都要重新教它 | `skill-recorder`、`skills-1` | 把流程固化成 skill |
| 找不到上個月那段對話 | `history-find` | 用模糊印象搜尋 |
| 想比較不同模型跑同一個任務 | `CLIProxyAPI`、`pilotfish`、`opencodex` | 統一入口後再比較 |
| 文件太長，讀不完又不能不讀 | `Markitdown`、`understand-anything` | 先轉格式，再轉成圖 |

## 內容卡片：每個工具該知道哪五件事

一句話用途不夠用的時候，看卡片。每張卡固定五欄，是因為這五欄正好對應你決定「要不要現在用它」的五個問題。

### 範例：`ppt-master`

| 欄位 | 內容 |
| --- | --- |
| 它解決什麼 | 把文件或主題變成真正可編輯的 PowerPoint，而不是圖片拼貼 |
| 什麼時候用 | 產出要交給別人、對方會在 PowerPoint 裡改；或需要轉場與動畫 |
| 前置條件 | 需要一份結構清楚的內容（大綱或文件），內容越亂，成品越亂 |
| 最小起手式 | 讀 README 的 Quickstart，先拿一份現成文件跑一次，不要從空白開始 |
| 替代方案／風險 | 只要看不想改，用 `open-slide` 或直接出 PDF 更快；內容沒整理好時，它只會把混亂排版得很整齊 |

### 範例：`claude-mem`

| 欄位 | 內容 |
| --- | --- |
| 它解決什麼 | 讓 agent 跨 session 記得專案背景、決策與踩過的坑 |
| 什麼時候用 | 同一個專案要聊很多次、每次都要重新自我介紹的時候 |
| 前置條件 | 要有穩定的工作目錄與可寫入的本機環境 |
| 最小起手式 | 在一個真實的小專案上跑，觀察它記住了什麼、漏掉什麼 |
| 替代方案／風險 | 專案一次就結束的話不需要；記憶越多檢索越慢，要定期清 |

### 範例：`speak-human-tw`

| 欄位 | 內容 |
| --- | --- |
| 它解決什麼 | 把繁體中文的 AI 腔改掉：過度對稱的句式、翻譯腔、半形標點 |
| 什麼時候用 | 文章要給人讀、要放上部落格或社群之前 |
| 前置條件 | 一篇你自己寫過、知道「好」長什麼樣的舊文當對照 |
| 最小起手式 | 拿自己上週寫的一段文字跑一次，比較改前改後 |
| 替代方案／風險 | 英文內容用 `humanizer`；改寫過度會把你的語氣也洗掉，定稿前要自己讀一遍 |

## 使用節奏

**每次開工前 30 秒**：三問篩選，講得出產出物再動手。

**每次卡住時**：看觸發表，不要憑印象翻清單。

**每週一次**：試用清單勾一格，跑不動就降級。

**每季一次**：重跑 `scripts/sync.py`，看「核心」有沒有真的被用過；沒用過的核心，隔一季就降級成「參考」。
