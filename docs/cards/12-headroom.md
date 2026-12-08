# 12｜headroom：送進模型前的壓縮層

> 一句話：在訊息送到 LLM 之前先壓縮——工具輸出、日誌、檔案、RAG 區塊都算，官方範例是把 55,957 token 的 prompt 壓到 24,340 token，還保住關鍵那行。

| 項目 | 內容 |
| --- | --- |
| 上游 | [headroomlabs-ai/headroom](https://github.com/headroomlabs-ai/headroom)（81.7k） |
| 語言／授權 | Python（另有 npm SDK）／Apache-2.0 |
| 安裝 | `pip install headroom-ai`，或 `uv tool install --python 3.13 "headroom-ai[all]"` |
| 你的 fork | [jokersosmart/headroom](https://github.com/jokersosmart/headroom) |

## 30 秒決定：先問兩個問題

1. 我的 context 常常滿，或對話到一半就開始「忘東忘西」嗎？
2. 我的 token 帳單讓我有感嗎？

- 兩題都「沒有」→ 關掉，多一層代理只是增加故障點。
- 任一題「有」→ 往下看。壓縮是少數「不改變流程就能省錢」的手段。

## 它在哪一層

| 層 | 做法 | 什麼時候停在這裡 |
| --- | --- | --- |
| 0 | 自己少貼一點、叫工具只輸出摘要 | 問題不嚴重 |
| 1 | `headroom wrap claude`，讓它在 agent 外面做壓縮 | 日常使用，最省事 |
| 2 | 起 proxy + SDK，接進自己的應用 | 你要在自己的程式裡控制 |

## 什麼情況該打開它

1. 你貼了一大段日誌或測試輸出，模型卻只回你最後幾行。
2. 長對話後半段品質明顯下降，你想把前面的雜訊壓掉但不敢刪。
3. 你在做 RAG，檢索回來的區塊太多，每次都塞爆 context。

## 最小起手式

```bash
uv tool install --python 3.13 "headroom-ai[all]"
headroom wrap claude
```

它是包在 agent 外面的，不是 agent 內部的外掛——裝好後照平常的方式用，差別在送出去的內容變少。

## 代價與風險

- 壓縮一定有可能失真。它宣稱關鍵行會逐字保留，但你要自己驗一次重要任務。
- 多一層代理就多一個故障點與延遲，出事時要先排除是不是它。
- 省的是 token，不是思考；壓過頭會讓模型缺少判斷所需的細節。

## 一句話帶走

**先量測，再壓縮。** 沒有數據的壓縮只是把東西丟掉，有數據的壓縮才叫優化。
