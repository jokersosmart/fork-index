# 核心 16 張工具卡

每張卡固定同一個骨架，照順序看就能決定「現在要不要用它」：

1. **一句話**：它是什麼
2. **30 秒決定**：兩個問題，兩題都是「不需要」就關掉
3. **它在哪一層**：最低成本的做法 → 用它 → 再往上的重方案
4. **什麼情況該打開它**：三個具體場景
5. **最小起手式**：第一步指令
6. **代價與風險**：什麼時候不該用它
7. **一句話帶走**

這個骨架借用 IBM 那支向量資料庫短片的教學結構：先給最省力的做法，只在必要時往上爬一層，最後用兩個問題收束。

## 卡片總表

| # | 工具 | 一句話 | 先問這兩個問題 | 多數時候該停在哪層 |
| --- | --- | --- | --- | --- |
| 01 | [skills-2](01-skills-2.md) | skill 的套件管理器 | 要取得還是寫 skill？有超過一個 agent 嗎？ | 1：`npx skills add` |
| 02 | [skills-1](02-skills-1.md) | 官方 skill 範例教材 | 要自己寫 skill 嗎？要處理 Office 檔嗎？ | 1：抄範例改 |
| 03 | [superpowers](03-superpowers.md) | 完整開發方法論 | 做超過一天嗎？會改需求嗎？ | 1：規格→計畫→執行 |
| 04 | [grill_me_skills](04-grill-me-skills.md) | 小而可組合的工程 skills | 要判斷權嗎？只要一兩個能力嗎？ | 1：裝單一 skill |
| 05 | [agent-skills-2](05-agent-skills-2.md) | Vercel 前端與部署 skills | 在寫前端嗎？Vercel 帳單有感嗎？ | 1：react-best-practices |
| 06 | [baoyu-skills](06-baoyu-skills.md) | 內容產線 skills | 在寫要發布的文章嗎？缺配圖還是缺內容？ | 1：只裝一個最痛的 |
| 07 | [Agent-Reach](07-agent-reach.md) | 讀社群平台的 CLI | 資料在社群上嗎？願意讓它用你的登入？ | 1：單一平台 |
| 08 | [agent-browser](08-agent-browser.md) | 給 agent 的瀏覽器 | 需要登入或點擊嗎？是動態內容嗎？ | 1：開頁→snapshot→點 |
| 09 | [firecrawl](09-firecrawl.md) | 網頁轉乾淨資料 | 超過十頁嗎？要內容還是欄位？ | 1：CLI 抓單頁 |
| 10 | [Markitdown](10-markitdown.md) | 文件轉 Markdown | 來源是二進位檔嗎？要結構還是排版？ | 1：單檔轉換 |
| 11 | [claude-mem](11-claude-mem.md) | 跨 session 記憶 | 會聊很多次嗎？每次都要重新自我介紹？ | 1：裝了自動記錄 |
| 12 | [headroom](12-headroom.md) | 送進模型前壓縮 | context 常滿嗎？帳單有感嗎？ | 1：`headroom wrap` |
| 13 | [hyperframes](13-hyperframes.md) | 用 HTML 寫影片 | 會重做很多次嗎？要精準控制嗎？ | 1：單一 HTML 場景 |
| 14 | [ppt-master](14-ppt-master.md) | 文件變原生 PPTX | 要交給人改嗎？有現成內容嗎？ | 1：文件產初稿 |
| 15 | [speak-human-tw](15-speak-human-tw.md) | 繁中去 AI 味 | 要給人讀嗎？覺得怪但說不出哪裡？ | 1：lite 版 |
| 16 | [anatomy](16-anatomy.md) | 等角機械插畫 | 要解釋怎麼運作嗎？靜態不夠嗎？ | 1：SVG 靜態圖 |

## 怎麼用這 16 張

**不要一次讀完。** 讀完 16 張跟讀完型錄一樣，什麼都記不住。

正確用法是：卡住的時候，從 [使用手冊](../PLAYBOOK.md) 的觸發表找到對應的卡，只讀那一張。讀完就動手，不要繼續往下看。

**每張卡的「它在哪一層」是重點。** 多數時候你該停在 0 或 1，不是每一層都要爬到頂。卡上寫的「什麼時候停在這裡」，就是幫你判斷現在該不該升級。

**試完要留下紀錄。** 跑過就在 [README 的試用進度](../../README.md#本季試用進度) 打勾；跑不動就把它從「核心」降級成「可轉星」，別讓它繼續掛在清單上。

## 這 16 張怎麼選出來的

從 196 個 fork 裡挑「彼此不重複、情境明確、現在就能跑」的。例如 `skills-2` 是入口（沒有它，其他 skill 裝不起來），`superpowers` 與 `grill_me_skills` 是兩種相反的開發哲學，`speak-human-tw` 對應你最常產出的中文內容。其餘 180 個不是不好，是還沒到需要它的時間點——需要時再從 [完整清單](../CATALOG.md) 查。
