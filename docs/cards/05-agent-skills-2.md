# 05｜agent-skills-2：Vercel 官方 skills

> 一句話：三個針對前端與部署的 skill——React 效能規則、UI 無障礙審查、Vercel 專案成本與效能稽核。

| 項目 | 內容 |
| --- | --- |
| 上游 | [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills)（35.6k） |
| 語言／授權 | JavaScript／MIT |
| 內容 | `vercel-optimize`、`react-best-practices`、`web-design-guidelines` |
| 你的 fork | [jokersosmart/agent-skills-2](https://github.com/jokersosmart/agent-skills-2) |

## 30 秒決定：先問兩個問題

1. 我現在在寫前端嗎？
2. 我的專案跑在 Vercel 上，而且帳單或延遲讓我有感嗎？

- 兩題都「沒有」→ 關掉，這三個 skill 都用不到。
- 第一題「有」→ 至少裝 `react-best-practices`，那是 40 多條按影響力排序的規則。
- 第二題也「有」→ 再裝 `vercel-optimize`，它會先撈指標再只看有問題的路由。

## 它在哪一層

| 層 | 做法 | 什麼時候停在這裡 |
| --- | --- | --- |
| 0 | 自己 review，靠經驗判斷 | 小專案、沒上線 |
| 1 | 裝 `react-best-practices` 或 `web-design-guidelines` | 寫元件、審 UI 的時候 |
| 2 | 裝 `vercel-optimize`，接上真實指標 | 已上線、要壓成本或查慢路由 |

## 什麼情況該打開它

1. 你正在寫新的 React／Next.js 元件，想一次就寫對資料抓取的方式。
2. 你想請人「看一下這個 UI」，但沒有人可以看。
3. 你的 Vercel 帳單突然變貴，不知道是哪幾條路由造成的。

## 最小起手式

```bash
npx skills add vercel-labs/agent-skills
```

裝完後直接說「用 web-design-guidelines 審這個頁面」，它會照 100 多條規則逐項檢查。

## 代價與風險

- `vercel-optimize` 需要能讀到 Vercel 專案的指標，沒接上就只是空殼。
- React 規則很具體，但有些是 Vercel 的偏好（例如特定的快取策略），不一定適用你的架構。
- 這三個 skill 只覆蓋前端與 Vercel，後端與資料庫它不管。

## 一句話帶走

**前端效能不是「感覺比較快」，是把 40 條規則逐條對照——這件事交給 agent 做，比你自己記快得多。**
