# 04｜grill_me_skills：小而可組合的工程 skills

> 一句話：Matt Pocock 每天在用的工程 skills，刻意做得很小、很好改、可以自己拼——對照那些「接管整個流程」的框架。

| 項目 | 內容 |
| --- | --- |
| 上游 | [mattpocock/skills](https://github.com/mattpocock/skills)（342.2k） |
| 語言／授權 | Shell／MIT |
| 立場 | 明確反對 vibe coding，也不喜歡 BMAD／Spec-Kit 那種「框架擁有流程」的做法 |
| 你的 fork | [jokersosmart/grill_me_skills](https://github.com/jokersosmart/grill_me_skills) |

## 30 秒決定：先問兩個問題

1. 我想要「被流程帶著走」，還是「保留判斷權」？
2. 我只需要一兩個能力，不是一整套方法論嗎？

- 想要被帶著走 → 去看 [03 superpowers](03-superpowers.md)。
- 想保留判斷權 → 這份就是為你寫的。它的設計前提是「你會自己判斷」。

## 它在哪一層

| 層 | 做法 | 什麼時候停在這裡 |
| --- | --- | --- |
| 0 | 讀它的 skill，理解那個思路，自己寫 | 你只想要一個想法，不想裝東西 |
| 1 | 裝單一 skill，改成自己的版本 | 常用、但要符合你的習慣 |
| 2 | 裝整套 plugin 跟著更新 | 你信任它的節奏，想持續跟著改 |

## 什麼情況該打開它

1. 你用過 superpowers 之類的重流程，覺得「太被綁住」。
2. 你想要的是「怎麼拆問題、怎麼問對問題」這種思考型的 skill。
3. 你想找可以直接搬進自己 `.agents/` 目錄、又看得懂每個字的範本。

## 最小起手式

```bash
claude plugin install mattpocock-skills@claude-plugins-official
```

Codex 用 `codex plugin add mattpocock-skills@mattpocock`；只想看不想裝，就從 GitHub 直接讀 `skills/` 底下的資料夾。

## 代價與風險

- 小代表「不完整」：它不會幫你管理整個專案，缺的流程要自己補。
- 同一種 agent 只裝一種來源，plugin 和 skills.sh 都裝會出現重複的 skill。
- 作者的立場很強，不認同的話會覺得每個 skill 都在跟你辯論。

## 一句話帶走

**「小、可改、可組合」的意思是：你還是駕駛，它只是比較好的方向盤。**
