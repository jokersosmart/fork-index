# 10｜Markitdown：文件轉 Markdown

> 一句話：微軟出的輕量轉檔工具，把 PDF、Word、PowerPoint、Excel、圖片、音訊、HTML、ZIP、YouTube 網址，全部轉成 LLM 讀得懂的 Markdown。

| 項目 | 內容 |
| --- | --- |
| 上游 | [microsoft/markitdown](https://github.com/microsoft/markitdown)（200.3k） |
| 語言／授權 | Python 3.10–3.14／MIT |
| 定位 | 給文字分析管線用，不是給人看的高保真轉檔 |
| 你的 fork | [jokersosmart/Markitdown](https://github.com/jokersosmart/Markitdown) |

## 30 秒決定：先問兩個問題

1. 我的來源是二進位檔案（PDF、Office、圖片）嗎？
2. 我要保留的是「結構」（標題、清單、表格），不是「排版」嗎？

- 來源是純文字 → 不需要它。
- 要的是像素級排版還原（例如要做印刷）→ 它不適合，輸出是給機器讀的。

## 它在哪一層

| 層 | 做法 | 什麼時候停在這裡 |
| --- | --- | --- |
| 0 | 直接複製貼上內容給模型 | 一頁、兩頁 |
| 1 | `markitdown file.pdf > file.md` | 單一檔案、要看內容 |
| 2 | 寫成批次腳本，整個資料夾一次轉 | 一個專案的參考資料、要建知識庫 |

## 什麼情況該打開它

1. 你收到一份 50 頁的 PDF，要問它問題，但不想一頁一頁貼。
2. 你要把散落的 Word、Excel 檔整理成一個可搜尋的筆記庫。
3. 你要把會議錄音、簡報、網頁全部轉成同一種格式，再交給模型處理。

## 最小起手式

```bash
pip install 'markitdown[all]'
markitdown path-to-file.pdf > document.md
```

`[all]` 是為了裝齊各種格式的解析器；只想處理 PDF 可以只裝必要的那幾個。

## 代價與風險

- 輸出是給機器讀的，複雜版面（多欄、浮動圖片、合併儲存格）會走鐘，別期待還原度。
- 圖片描述與語音轉錄依賴外部服務，不是全本機。
- **安全提醒**（README 自己強調）：它以當前行程的權限做 I/O，等於 `open()` 或 `requests.get()`。不要拿來源不明的檔案直接轉。

## 一句話帶走

**先把格式統一，再談理解。** 文件轉 Markdown 是整條資料管線裡最便宜、回報最高的一步。
