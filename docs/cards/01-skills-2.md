# 01｜skills-2：`npx skills`

> 一句話：skill 的套件管理器。一條指令把別人的技能裝進你的 agent，不用手動複製資料夾、也不用管每個 agent 的目錄規格。

| 項目 | 內容 |
| --- | --- |
| 上游 | [vercel-labs/skills](https://github.com/vercel-labs/skills)（42.7k） |
| 語言／授權 | TypeScript／MIT |
| 支援 | 80 種 agent：Claude Code、Codex、Cursor、OpenCode 等 |
| 你的 fork | [jokersosmart/skills-2](https://github.com/jokersosmart/skills-2) |

## 30 秒決定：先問兩個問題

1. 我現在是要**取得**別人的 skill，還是要**寫**自己的？
2. 我有超過一個 agent 在輪流用嗎？

- 兩題都答「沒有」→ 關掉這張卡。手動把一個 `SKILL.md` 貼進專案就夠了。
- 任一題答「有」→ 往下看，值得花五分鐘裝好。

## 它在哪一層

| 層 | 做法 | 什麼時候停在這裡 |
| --- | --- | --- |
| 0 | 手動把 `SKILL.md` 放進專案的 `.agents/skills/` | 只有一個 skill、只用一個 agent |
| 1 | `npx skills add <repo>` | 要裝多個 skill，或跨專案共用（加 `-g`） |
| 2 | `npx skills find` 逛 [skills.sh](https://skills.sh) | 不知道自己需要什麼，想先看有什麼 |

## 什麼情況該打開它

1. 看到一個 skill repo 想試，但不想研究它的目錄結構。
2. 同一個 skill 要在 Claude Code 和 Codex 都用，不想維護兩份。
3. 專案要交接，想把「這個專案需要哪些 skill」變成一條可重複執行的指令。

## 最小起手式

```bash
npx skills add vercel-labs/agent-skills --skill web-design-guidelines -a claude-code
```

需要 Node 22.20 以上。裝完重開 agent，相關任務時它會自己挑出來用。

## 代價與風險

- 裝太多 skill 會讓每次對話都背著一堆用不到的指令，context 變胖。只裝當下要用的。
- 它只負責搬檔案，不負責更新。上游改了要自己重跑一次。
- 專案層安裝會把檔案寫進 repo，裝完看一眼 `.gitignore`。

## 一句話帶走

**先有套件管理器，再談技能庫。** 沒有它，你收藏的三十個 skill 最後會變成三十個散落的資料夾。
