# 02｜skills-1：Anthropic 官方 skill 範例

> 一句話：官方示範庫。寫自己的 skill 之前，先看別人怎麼把一個工作流程拆成 `SKILL.md` 加腳本。

| 項目 | 內容 |
| --- | --- |
| 上游 | [anthropics/skills](https://github.com/anthropics/skills)（205.6k） |
| 語言／授權 | Python／多數 Apache-2.0 |
| 特別之處 | 內含驅動 Claude 文件能力的 `docx`／`pdf`／`pptx`／`xlsx` 四個正式在用的 skill |
| 你的 fork | [jokersosmart/skills-1](https://github.com/jokersosmart/skills-1) |

## 30 秒決定：先問兩個問題

1. 我打算**自己寫**一個 skill 嗎？
2. 我要處理的是文件（Word、PDF、PPT、Excel）嗎？

- 兩題都「不是」→ 先去看別人的成品，這份是教材不是工具。
- 想寫 skill → 抄它的結構最快，比讀文件快三倍。

## 它在哪一層

| 層 | 做法 | 什麼時候停在這裡 |
| --- | --- | --- |
| 0 | 讀 `SKILL.md` 的寫法，照格式手寫一個 | 只有一個很小的流程要固化 |
| 1 | 拿官方某個範例改成自己的 | 需要處理檔案、需要腳本輔助 |
| 2 | 直接裝 `document-skills` plugin 用它的文件能力 | 現在就要處理 docx／pdf，不想自己寫 |

## 什麼情況該打開它

1. 你已經重複教 agent 同一套流程三次，想把它固化成 skill。
2. 你需要讓 agent 產生或編輯真正的 Office 檔案，而不是 Markdown。
3. 你想知道「一個好 skill 該長什麼樣」——它有分層的範例，從玩具到生產級都有。

## 最小起手式

```bash
/plugin install document-skills@anthropic-agent-skills
```

裝好後直接說「用 PDF skill 把這份表單的欄位抓出來」。想寫自己的，先開 `skills/` 底下任一個資料夾看 `SKILL.md` 的段落順序。

## 代價與風險

- 範例是為 Claude 設計的，換到別的 agent 需要調整觸發描述。
- 文件處理 skill 依賴特定執行環境，不是純文字貼上就能跑。
- 這是教材庫，不是「裝了就變強」的工具；沒讀就裝，只會多佔 context。

## 一句話帶走

**寫 skill 的本質是把「你已經會的事」寫成別人（或未來的你）照著做就能重現的步驟。**
