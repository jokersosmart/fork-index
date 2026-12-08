# 08｜agent-browser：給 agent 的瀏覽器

> 一句話：一個 Rust CLI，把瀏覽器拆成「開頁面、看元素、點一下、再看一次」的短指令，讓 agent 一步一步操作網頁。

| 項目 | 內容 |
| --- | --- |
| 上游 | [vercel-labs/agent-browser](https://github.com/vercel-labs/agent-browser)（55.8k） |
| 語言／授權 | Rust／Apache-2.0 |
| 核心設計 | `snapshot` 回傳無障礙樹，每個元素有 `@e1` 這種參照碼 |
| 你的 fork | [jokersosmart/agent-browser](https://github.com/jokersosmart/agent-browser) |

## 30 秒決定：先問兩個問題

1. 目標網頁需要登入、點擊、或填表嗎？
2. 我要抓的內容是 JavaScript 動態載入的嗎？

- 兩題都「不用」→ 別用它。[09 firecrawl](09-firecrawl.md) 或 `curl` 更快。
- 任一題「是」→ 這是目前最直接的做法。

## 它在哪一層

| 層 | 做法 | 什麼時候停在這裡 |
| --- | --- | --- |
| 0 | `curl` 抓 HTML，或 firecrawl 的 scrape | 靜態頁面 |
| 1 | agent-browser：開頁 → snapshot → 點 → 再 snapshot | 需要登入、點擊、分頁 |
| 2 | 寫成腳本，加上重試與錯誤處理 | 每天都要跑同一個流程 |

## 什麼情況該打開它

1. 你要抓的資料在登入後才看得到（後台、會員頁、內部系統）。
2. 表單流程很長，你想讓 agent 一次做完：填資料、送出、確認結果。
3. 你想讓 agent 自己驗證「我剛剛那一步到底有沒有成功」——這是它跟傳統爬蟲最大的差別。

## 最小起手式

```bash
npm install -g agent-browser
agent-browser install        # 第一次要下載 Chrome for Testing
agent-browser open example.com
agent-browser snapshot -i    # 只看可互動元素，每個都有 @e 參照碼
```

不想裝也可以：`npx agent-browser open example.com`。

## 代價與風險

- 慢。每一步都是一次指令往返，複雜流程會花上幾十秒到幾分鐘。
- 遇到驗證碼、反爬偵測、或需要 2FA 的站台會卡住，這不是它能解決的問題。
- 它用的是你的瀏覽器環境，登入狀態等於你的身分。只在你信任的目標上跑。

## 一句話帶走

**「看得到才算做到」——它每一步都重新讀頁面，所以它不會像傳統爬蟲那樣，以為自己成功了其實沒有。**
