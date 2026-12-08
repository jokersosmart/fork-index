#!/usr/bin/env python3
"""Draw docs/overview.png from data/forks.json (cumulative growth + action mix)."""
import json
from collections import Counter
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm

ROOT = Path(__file__).resolve().parent.parent
INK, MUTED, ACCENT, GRID = "#1b1b19", "#6b6b66", "#2f5d50", "#e3e2dd"

font_path = next((f for f in fm.findSystemFonts() if "NotoSansCJK-Regular" in f), None)
if font_path:
    fm.fontManager.addfont(font_path)
    plt.rcParams["font.family"] = fm.FontProperties(fname=font_path).get_name()
plt.rcParams["axes.unicode_minus"] = False

forks = json.loads((ROOT / "data/forks.json").read_text(encoding="utf-8"))["forks"]
months = sorted(Counter(f["created"][:7] for f in forks))
per_month = Counter(f["created"][:7] for f in forks)

fig, axes = plt.subplots(1, 2, figsize=(13, 4.6), gridspec_kw={"width_ratios": [1.35, 1]})

ax = axes[0]
cum, total = [], 0
for m in months:
    total += per_month[m]
    cum.append(total)
ax.plot(range(len(months)), cum, color=ACCENT, lw=2.2, marker="o", ms=5, zorder=3)
ax.fill_between(range(len(months)), cum, color=ACCENT, alpha=0.08)
for i, (m, v) in enumerate(zip(months, cum)):
    if m.endswith(("03", "08", "11", "12")):
        ax.annotate(str(v), (i, v), textcoords="offset points", xytext=(0, 9),
                    ha="center", fontsize=9, color=INK)
ax.set_xticks(range(len(months)))
ax.set_xticklabels([m[2:] for m in months], fontsize=9, color=MUTED)
ax.set_ylim(0, max(cum) * 1.12)
ax.set_title(f"累積 fork 數量：一年內從 0 到 {cum[-1]}", fontsize=13, color=INK, loc="left", pad=12)
ax.grid(axis="y", color=GRID, lw=0.8)
ax.set_axisbelow(True)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
for s in ("left", "bottom"):
    ax.spines[s].set_color(GRID)
ax.tick_params(colors=MUTED, length=0)
last_month_count = per_month[months[-1]]
day = max(f["created"][8:10] for f in forks if f["created"][:7] == months[-1])
ax.annotate(f"{months[-1][5:]} 月前 {int(day)} 天就新增 {last_month_count} 個",
            xy=(len(months) - 1.05, cum[-1] - 6), xytext=(len(months) - 8, max(cum) * 1.02),
            fontsize=9.5, color=MUTED,
            arrowprops=dict(arrowstyle="->", color=MUTED, lw=1, connectionstyle="arc3,rad=-.2"))

ax = axes[1]
order = ["核心", "參考", "可轉星", "釋放"]
colors = ["#1f6f4a", "#3a4a6b", "#8a5a00", "#8c2f2f"]
counts = Counter(f["action"] for f in forks)
vals = [counts[o] for o in order]
bars = ax.barh(order[::-1], vals[::-1], color=colors[::-1], height=0.55)
for b, v in zip(bars, vals[::-1]):
    ax.text(v + max(vals) * 0.02, b.get_y() + b.get_height() / 2, str(v),
            va="center", fontsize=10.5, color=INK)
ax.set_title("處置建議分布", fontsize=13, color=INK, loc="left", pad=12)
ax.set_xlim(0, max(vals) * 1.18)
for s in ("top", "right", "left"):
    ax.spines[s].set_visible(False)
ax.spines["bottom"].set_color(GRID)
ax.tick_params(colors=MUTED, length=0)

plt.tight_layout(pad=2)
out = ROOT / "docs" / "overview.png"
out.parent.mkdir(exist_ok=True)
plt.savefig(out, dpi=170, facecolor="white")
print("wrote", out)
