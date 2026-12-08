# 07｜Agent-Reach：讓 agent 讀得到社群平台

> 一句話：一個 CLI，讓 agent 搜尋與閱讀 X、Reddit、YouTube、小紅書、B 站這些它平常上不去的平台，不用一家一家申請 API。

| 項目 | 內容 |
| --- | --- |
| 上游 | [Panniantong/Agent-Reach](https://github.com/Panniantong/Agent-Reach)（118.4k） |
| 語言／授權 | Python 3.10+／MIT |
| 安裝方式 | 把 `install.md` 的網址丟給 agent，讓它自己裝完 |
| 你的 fork | [jokersosmart/Agent-Reach](https://github.com/jokersosmart/Agent-Reach) |

## 30 秒決定：先問兩個問題

1. 我要的資料在社群平台上，而不是在部落格或官網上嗎？
2. 我願意讓它在本機裝東西、用我的登入狀態嗎？

- 第一題「不是」→ 用 [09 firecrawl](09-firecrawl.md) 就好，一般網頁不需要它。
- 第二題「不願意」→ 關掉。它的運作前提就是本機執行與登入。

## 它在哪一層

| 層 | 做法 | 什麼時候停在這裡 |
| --- | --- | --- |
| 0 | 手動複製貼上幾則貼文 | 只要看一兩則 |
| 1 | 用它的 CLI 抓單一平台 | 研究一個主題、一個平台 |
| 2 | 多平台常態化研究，寫成固定流程 | 每週都要追蹤同樣幾個來源 |

## 什麼情況該打開它

1. 你想知道某個工具在 X 或 Reddit 上的真實評價，而不是官網說法。
2. 你要做市場調查，需要跨平台蒐集同一主題的討論。
3. 你想追蹤某個作者或話題，但不想每天手動開五個網站。

## 最小起手式

把這段丟給你的 agent：

```
帮我安装 Agent Reach：https://raw.githubusercontent.com/Panniantong/Agent-Reach/main/docs/install.md
```

這是它設計的安裝方式——由 agent 自己讀安裝說明、自己裝完。

## 代價與風險

- **PyPI 上叫 `agent-reach` 的套件不是這個專案**，只能從上面那個 GitHub 安裝路徑裝。
- 所有東西裝在 `~/.agent-reach/`，登入狀態也在那裡，換電腦要重來。
- 平台改版、反爬升級時會失效；它靠的是平台前端，不是官方 API，本質上比較脆弱。

## 一句話帶走

**它把「申請五家 API」換成「裝一個 CLI」，代價是你得接受它隨時可能因為平台改版而壞掉。**
