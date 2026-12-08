#!/usr/bin/env python3
"""Sync the fork index from GitHub.

Reads  : data/curation.json   (hand-maintained: repo -> [category, action, note])
Fetches: all forked repos of the authenticated user via `gh api`
Writes : data/forks.json, data/forks.csv, docs/CATALOG.md, docs/index.html
         and the block between INDEX:BEGIN / INDEX:END markers in README.md

Usage:
    python3 scripts/sync.py                # sync + regenerate everything
    python3 scripts/sync.py --offline      # regenerate from data/forks.json (no network)

Forks that are not present in curation.json are reported at the end and listed
in README under "待分類", so nothing silently falls through the cracks.
"""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import html
import json
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CURATION = ROOT / "data" / "curation.json"
FORKS_JSON = ROOT / "data" / "forks.json"
FORKS_CSV = ROOT / "data" / "forks.csv"
CATALOG = ROOT / "docs" / "CATALOG.md"
SITE = ROOT / "docs" / "index.html"
README = ROOT / "README.md"

BEGIN = "<!-- INDEX:BEGIN -->"
END = "<!-- INDEX:END -->"

CATEGORIES = {
    "A": ("Agent 技能與框架", "Skill 包、方法論、代理團隊與規格驅動開發"),
    "B": ("Coding Agent 執行環境", "harness、CLI 代理、多模型路由、用量監控、審查介面"),
    "C": ("記憶、上下文與程式碼理解", "持久記憶、壓縮、程式碼知識圖、RAG"),
    "D": ("文件、知識庫與筆記", "文件解析、OCR、RAG 平台、筆記與知識庫"),
    "E": ("設計、圖表與簡報", "架構圖、簡報、UI/UX 與視覺設計"),
    "F": ("影片、動態與語音", "影片生成與剪輯、動態設計、語音、字幕"),
    "G": ("瀏覽器、抓取與資料蒐集", "瀏覽器自動化、爬取、社群資料研究"),
    "H": ("寫作、行銷與社群", "文案、SEO、去 AI 味、社群發文"),
    "I": ("開發環境與工程工具", "Git、WSL、代理、金流、Google Workspace、試算表"),
    "J": ("安全、審查與品質", "安全稽核、紅隊、程式碼審查、完成度驗證"),
    "K": ("學習資源與清單", "課程、路線圖、awesome 清單"),
    "L": ("生活與實驗性小工具", "桌面小工具、生活自動化、實驗性專案"),
    "-": ("已失效", "DMCA 下架或無法存取"),
}
ACTION_ORDER = ["核心", "參考", "可轉星", "釋放"]
ACTION_DESC = {
    "核心": "本季就該實際跑一次（見「核心清單」的起手式）",
    "參考": "需要時再回來查，保留 fork 不佔成本",
    "可轉星": "與上游零差異且非必要；可刪 fork 改按 star，索引仍留有記錄",
    "釋放": "失效、已遷移或低價值；建議直接刪除",
}


def gh(*args: str) -> str:
    res = subprocess.run(["gh", "api", *args], capture_output=True, text=True)
    if res.returncode != 0:
        raise subprocess.CalledProcessError(res.returncode, ["gh", "api", *args],
                                            output=res.stdout, stderr=res.stderr)
    return res.stdout


def gh_json(*args: str):
    return json.loads(gh(*args))


def days_since(iso: str | None) -> int | None:
    if not iso:
        return None
    if len(iso) == 10:
        d = dt.datetime.fromisoformat(iso).replace(tzinfo=dt.timezone.utc)
    else:
        d = dt.datetime.fromisoformat(iso.replace("Z", "+00:00"))
        if d.tzinfo is None:
            d = d.replace(tzinfo=dt.timezone.utc)
    return (dt.datetime.now(dt.timezone.utc) - d).days


def fetch_live(login: str) -> dict:
    repos: list[dict] = []
    page = 1
    while True:
        batch = gh_json(f"user/repos?per_page=100&affiliation=owner&page={page}")
        repos += batch
        if len(batch) < 100:
            break
        page += 1
    forks = [r for r in repos if r.get("fork")]
    print(f"fetched {len(repos)} repos, {len(forks)} forks", file=sys.stderr)

    parent_cache: dict[str, dict] = {}

    def parent_meta(full: str) -> dict:
        if full not in parent_cache:
            try:
                p = gh_json(f"repos/{full}")
                parent_cache[full] = {
                    "default_branch": p.get("default_branch", "main"),
                    "stars": p.get("stargazers_count"),
                    "lang": p.get("language"),
                    "desc": p.get("description"),
                    "pushed": p.get("pushed_at"),
                    "archived": p.get("archived"),
                    "license": (p.get("license") or {}).get("spdx_id"),
                }
            except subprocess.CalledProcessError:
                parent_cache[full] = {"default_branch": "main", "error": True}
        return parent_cache[full]

    def one(r: dict) -> dict:
        name = r["name"]
        item = {
            "repo": name,
            "url": r["html_url"],
            "created": r["created_at"][:10],
            "pushed": r["pushed_at"][:10],
            "size_kb": r["size"],
            "default_branch": r["default_branch"],
            "status": "ok",
        }
        try:
            detail = gh_json(f"repos/{login}/{name}")
        except subprocess.CalledProcessError as exc:
            msg = (exc.stderr or "") + (exc.output or "") + str(exc)
            item["status"] = "blocked" if ("451" in msg or "blocked" in msg.lower()) else "error"
            item["detail"] = msg.splitlines()[0][:160]
            item.update(parent=None, parent_url=None, stars=None, lang=None,
                        parent_desc=None, parent_pushed=None, parent_archived=None,
                        ahead=None, behind=None)
            return item
        p = detail.get("parent") or {}
        item["parent"] = p.get("full_name")
        item["parent_url"] = p.get("html_url")
        pm = parent_meta(p["full_name"]) if p.get("full_name") else {}
        item["stars"] = p.get("stargazers_count") if p else None
        item["lang"] = detail.get("language") or p.get("language")
        item["parent_desc"] = p.get("description")
        item["parent_pushed"] = (p.get("pushed_at") or "")[:10] or None
        item["parent_archived"] = bool(p.get("archived"))
        item["license"] = (p.get("license") or {}).get("spdx_id")
        item["ahead"] = item["behind"] = None
        if p.get("full_name"):
            try:
                cmp = gh_json(
                    f"repos/{login}/{name}/compare/{pm.get('default_branch', 'main')}..."
                    f"{r['default_branch']}"
                )
                item["ahead"], item["behind"] = cmp["ahead_by"], cmp["behind_by"]
            except subprocess.CalledProcessError:
                pass
        return item

    with ThreadPoolExecutor(max_workers=8) as ex:
        rows = list(ex.map(one, forks))
    rows.sort(key=lambda x: x["repo"].lower())
    return {"generated": dt.date.today().isoformat(), "login": login, "forks": rows}


def apply_curation(data: dict) -> dict:
    curation = json.loads(CURATION.read_text(encoding="utf-8"))
    curation.pop("_meta", None)
    uncurated = []
    for f in data["forks"]:
        cur = curation.get(f["repo"])
        if cur:
            f["cat"], f["action"], f["note"] = cur[0], cur[1], cur[2]
        else:
            uncurated.append(f["repo"])
            f["cat"] = "?" if f["status"] != "blocked" else "-"
            f["action"] = "參考"
            f["note"] = (f.get("parent_desc") or "")[:60]
    data["uncurated"] = uncurated
    # curation entries whose repo disappeared (deleted / renamed)
    names = {f["repo"] for f in data["forks"]}
    data["orphan_curation"] = sorted(k for k in curation if k not in names)
    return data


def stats(data: dict) -> dict:
    forks = data["forks"]
    live = [f for f in forks if f["status"] == "ok"]
    s = {
        "total": len(forks),
        "live": len(live),
        "blocked": len([f for f in forks if f["status"] == "blocked"]),
        "untouched": len([f for f in live if f.get("ahead") == 0]),
        "modified": [f for f in live if (f.get("ahead") or 0) > 0],
        "stale_parent": [f for f in live if (days_since(f.get("parent_pushed")) or 0) > 365],
        "median_stars": sorted([f["stars"] or 0 for f in live])[len(live) // 2] if live else 0,
        "recent_month": len([f for f in forks if f["created"][:7] == forks[0]["created"][:7]]) if forks else 0,
    }
    months: dict[str, int] = {}
    for f in forks:
        months[f["created"][:7]] = months.get(f["created"][:7], 0) + 1
    s["months"] = sorted(months.items())
    s["this_month"] = months.get(dt.date.today().strftime("%Y-%m"), 0)
    return s


def fmt_stars(n) -> str:
    if n is None:
        return "—"
    if n >= 1000:
        return f"{n / 1000:.1f}k".replace(".0k", "k")
    return str(n)


def short_parent(url: str | None) -> str:
    if not url:
        return "—"
    return url.replace("https://github.com/", "")


def md_escape(t: str) -> str:
    return (t or "").replace("|", "\\|")


def write_csv(data: dict) -> None:
    cols = ["repo", "cat", "cat_name", "action", "note", "parent", "stars", "lang",
            "created", "parent_pushed", "ahead", "status", "url", "parent_url"]
    with FORKS_CSV.open("w", newline="", encoding="utf-8-sig") as fh:
        w = csv.writer(fh)
        w.writerow(cols)
        for f in data["forks"]:
            w.writerow([f["repo"], f["cat"], CATEGORIES.get(f["cat"], ("待分類",))[0],
                        f["action"], f["note"], f["parent"], f["stars"], f["lang"],
                        f["created"], f["parent_pushed"], f["ahead"], f["status"],
                        f["url"], f["parent_url"]])


def write_catalog(data: dict) -> None:
    s = stats(data)
    out = [f"# 完整清單（{s['total']} 個 fork）", "",
           f"自動產生於 {data['generated']}。依分類排列，同類再依處置建議與星數排序。",
           "", "處置建議說明：", ""]
    out += [f"- **{k}**：{v}" for k, v in ACTION_DESC.items()]
    out.append("")
    for code, (name, desc) in CATEGORIES.items():
        rows = [f for f in data["forks"] if f["cat"] == code]
        if not rows:
            continue
        rows.sort(key=lambda f: (ACTION_ORDER.index(f["action"]), -(f["stars"] or 0)))
        out += [f"## {name}（{len(rows)}）", "", f"{desc}", "",
                "| 專案 | 處置 | 用途 | 上游 | 星 | 語言 | 建立 | 上游更新 | 自有改動 |",
                "| --- | --- | --- | --- | ---: | --- | --- | --- | ---: |"]
        for f in rows:
            parent = f"[{short_parent(f['parent_url'])}]({f['parent_url']})" if f["parent_url"] else "—"
            ahead = "—" if f["ahead"] is None else ("無" if f["ahead"] == 0 else f"+{f['ahead']}")
            out.append(
                f"| [{f['repo']}]({f['url']}) | {f['action']} | {md_escape(f['note'])} | {parent} "
                f"| {fmt_stars(f['stars'])} | {f['lang'] or '—'} | {f['created']} "
                f"| {f['parent_pushed'] or '—'} | {ahead} |"
            )
        out.append("")
    if data.get("uncurated"):
        out += ["## 待分類", ""] + [f"- {n}" for n in data["uncurated"]] + [""]
    CATALOG.write_text("\n".join(out), encoding="utf-8")


def write_site(data: dict) -> None:
    s = stats(data)
    payload = {
        "generated": data["generated"],
        "login": data["login"],
        "stats": {k: s[k] for k in ("total", "live", "blocked", "untouched", "median_stars", "this_month")},
        "categories": {k: {"name": v[0], "desc": v[1]} for k, v in CATEGORIES.items()},
        "actions": ACTION_DESC,
        "forks": [
            {
                "r": f["repo"], "c": f["cat"], "a": f["action"], "n": f["note"],
                "p": short_parent(f["parent_url"]), "pu": f["parent_url"], "s": f["stars"],
                "l": f["lang"], "d": f["created"], "pp": f["parent_pushed"],
                "ah": f["ahead"], "st": f["status"], "u": f["url"],
            }
            for f in data["forks"]
        ],
    }
    tpl = (Path(__file__).resolve().parent / "template.html").read_text(encoding="utf-8")
    SITE.parent.mkdir(parents=True, exist_ok=True)
    SITE.write_text(tpl.replace("/*__DATA__*/null", json.dumps(payload, ensure_ascii=False)),
                    encoding="utf-8")


def write_readme_block(data: dict) -> None:
    s = stats(data)
    forks = data["forks"]
    core = sorted([f for f in forks if f["action"] == "核心"], key=lambda f: -(f["stars"] or 0))
    cat_rows = []
    for code, (name, desc) in CATEGORIES.items():
        rows = [f for f in forks if f["cat"] == code]
        if not rows:
            continue
        c = len([f for f in rows if f["action"] == "核心"])
        cat_rows.append(f"| {name} | {len(rows)} | {c} | {desc} |")
    lines = [BEGIN, "", "## 儀表板", "",
             "| 指標 | 數值 |", "| --- | --- |",
             f"| Fork 總數 | {s['total']} |",
             f"| 與上游零差異（純書籤） | {s['untouched']} |",
             f"| 有自有改動 | {len(s['modified'])} |",
             f"| 本月新增 | {s['this_month']} |",
             f"| 已失效（DMCA／無法存取） | {s['blocked']} |",
             f"| 上游星數中位數 | {fmt_stars(s['median_stars'])} |",
             f"| 上游已停更超過一年 | {len(s['stale_parent'])} |", "",
             f"最後同步：{data['generated']}", "",
             "## 分類總覽", "",
             "| 分類 | 數量 | 核心 | 範圍 |", "| --- | ---: | ---: | --- |"]
    lines += cat_rows
    cards = {}
    for p in (ROOT / "docs" / "cards").glob("[0-9]*-*.md"):
        num, _, slug = p.stem.partition("-")
        cards[slug] = (num, f"docs/cards/{p.name}")

    lines += ["", "## 核心清單：本季要真的跑一次", "",
              "每個核心項目都有一張卡：一句話、兩個決策問題、它在哪一層、起手式與風險。卡表見 [docs/cards](docs/cards/README.md)。", "",
              "| 專案 | 用途 | 上游 | 星 |", "| --- | --- | --- | ---: |"]
    for f in core:
        parent = f"[{short_parent(f['parent_url'])}]({f['parent_url']})" if f["parent_url"] else "—"
        slug = f["repo"].lower().replace("_", "-")
        if slug in cards:
            num, path = cards[slug]
            name = f"[{f['repo']}]({path}) <sub>卡 {num}</sub>"
        else:
            name = f"[{f['repo']}]({f['url']})"
        lines.append(f"| {name} | {md_escape(f['note'])} | {parent} | {fmt_stars(f['stars'])} |")
    if data.get("uncurated"):
        lines += ["", "## 待分類（新 fork，請補上分類）", ""]
        lines += [f"- [ ] {n}" for n in data["uncurated"]]
    lines += ["", f"> 完整 {s['total']} 筆清單見 [docs/CATALOG.md](docs/CATALOG.md)；可搜尋儀表板見 [docs/index.html](docs/index.html)。", END]

    text = README.read_text(encoding="utf-8") if README.exists() else f"{BEGIN}\n{END}\n"
    pre, _, rest = text.partition(BEGIN)
    _, _, post = rest.partition(END)
    merged = pre + "\n".join(lines) + post

    # keep the hand-written narrative in sync with the generated numbers
    counts = {"total": s["total"], "untouched": s["untouched"], "blocked": s["blocked"],
              "core": len(core), "ref": len([f for f in forks if f["action"] == "參考"]),
              "star": len([f for f in forks if f["action"] == "可轉星"]),
              "drop": len([f for f in forks if f["action"] == "釋放"]),
              "this_month": s["this_month"],
              "ab": len([f for f in forks if f["cat"] in ("A", "B")]),
              "ef": len([f for f in forks if f["cat"] in ("E", "F")]),
              "h": len([f for f in forks if f["cat"] == "H"])}
    for k, v in counts.items():
        merged = merged.replace("{{" + k + "}}", str(v))
    README.write_text(merged, encoding="utf-8")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--offline", action="store_true", help="regenerate from data/forks.json")
    ap.add_argument("--login", default=os.environ.get("GH_LOGIN", "jokersosmart"))
    args = ap.parse_args()

    if args.offline:
        data = json.loads(FORKS_JSON.read_text(encoding="utf-8"))
    else:
        data = fetch_live(args.login)
        data = apply_curation(data)
        FORKS_JSON.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")

    write_csv(data)
    write_catalog(data)
    write_site(data)
    write_readme_block(data)

    if data.get("uncurated"):
        print("NEW FORKS NEEDING CURATION:")
        for n in data["uncurated"]:
            print("  -", n)
    if data.get("orphan_curation"):
        print("CURATION ENTRIES WITHOUT A FORK:", data["orphan_curation"])
    print("wrote:", FORKS_CSV.name, CATALOG.name, SITE.name, README.name)


if __name__ == "__main__":
    main()
