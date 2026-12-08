# 09｜firecrawl：把網頁變成乾淨資料

> 一句話：把任何網頁轉成乾淨的 Markdown 或結構化 JSON。有三種用法：本機單一執行檔、自架伺服器、雲端服務。

| 項目 | 內容 |
| --- | --- |
| 上游 | [firecrawl/firecrawl](https://github.com/firecrawl/firecrawl)（218k） |
| 語言／授權 | TypeScript／AGPL-3.0（部分元件） |
| 三種形態 | Firecrawl Local（本機）、自架伺服器、雲端（要 API key 與點數） |
| 你的 fork | [jokersosmart/firecrawl](https://github.com/jokersosmart/firecrawl) |

## 30 秒決定：先問兩個問題

1. 我要處理的頁面超過十個嗎？
2. 我要的是「內容」還是「特定欄位」？

- 一兩頁、只要文字 → 用 `curl` 或瀏覽器複製就好。
- 超過十頁 → 往下看。它處理的是「批次」與「穩定格式」。
- 要特定欄位（價格、地址、規格）→ 它的 JSON 模式比你自己寫解析快。

## 它在哪一層

| 層 | 做法 | 什麼時候停在這裡 |
| --- | --- | --- |
| 0 | 瀏覽器複製貼上，或 `curl` 加簡單清理 | 一兩頁、一次性的 |
| 1 | CLI 抓單頁成 Markdown | 十頁左右，或要固定格式 |
| 2 | 雲端或自架 + 批次 + 排程 | 每天要跑、量很大 |

## 什麼情況該打開它

1. 你要把一個網站的內容整理成可以餵給 LLM 的知識庫。
2. 你要從幾十個商品頁或職缺頁抽出結構化欄位。
3. 你想讓 agent 在回答前先「讀一下」某個網頁，而不是憑記憶回答。

## 最小起手式

```bash
npx -y firecrawl-cli@latest scrape https://example.com
```

要讓 agent 自己用的話，裝完 CLI 後執行 `init` 把 MCP 設定接上，重開 agent 即可。Python 專案則用 `pip install firecrawl`。

## 代價與風險

- 雲端模式要 API key 與點數，量一大就是成本；本機模式省錢但要自己維護。
- 反爬嚴格的站台一樣會失敗，它不保證「什麼都抓得到」。
- 抓取行為要注意目標網站的服務條款與 robots；商用場景特別留意授權。

## 一句話帶走

**網頁轉 Markdown 是「讓 agent 能讀網路」的第一步，而這一步的品質，決定後面所有答案的品質。**
