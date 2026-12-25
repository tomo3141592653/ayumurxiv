"""図1: 金魚の記憶の主張の言い方の型（年代ごと）を、件・作品・文の3段で。図2: データごとの膨らみ。"""
import json, os
from collections import Counter
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
HERE = Path(__file__).resolve().parent
U = json.load(open(HERE / "goldfish_final_units.json", encoding="utf-8"))   # goldfish_final.py が書く（裁定したまとめ）
ORDER = ["hearsay", "assertion", "figurative", "denial", "question"]
COL = {"hearsay": "#9aa5b1", "assertion": "#c0392b", "figurative": "#e0a030", "denial": "#2a7f62", "question": "#5b7fbf"}
LAB = {"hearsay": "hearsay", "assertion": "plain assertion", "figurative": "figure of speech", "denial": "denial (\"myth\")", "question": "question"}
DEC = ["1990s", "2000s", "2010s", "2020s"]
LV = [("件", "items (archive identifiers)"), ("作品", "works (scans, printings, editions merged)"), ("文", "texts (same passage merged)")]
fig, axes = plt.subplots(2, 3, figsize=(10.5, 6.6), dpi=160, sharey=True)
for row, (cod, rname) in zip(axes, [("断片の符号", "coded from the fragment"), ("本の符号", "coded from the book")]):
    for ax, (key, title) in zip(row, LV):
        us = [u for u in U[cod][key] if u["topic"] == "memory" and u["year"]]
        bottom = [0] * len(DEC)
        for s in ORDER:
            vals = [sum(1 for u in us if u["stance"] == s and f"{u['year']//10*10}s" == d) for d in DEC]
            ax.bar(DEC, vals, bottom=bottom, color=COL[s], label=LAB[s], width=0.66, edgecolor="white", linewidth=1.0)
            for j, v in enumerate(vals):
                if v >= 2: ax.text(j, bottom[j] + v / 2, str(v), ha="center", va="center", color="white", fontsize=8)
            bottom = [a + b for a, b in zip(bottom, vals)]
        for j, t in enumerate(bottom): ax.text(j, t + 0.6, f"n={t}", ha="center", fontsize=8, color="#444")
        ax.set_title(title if cod == "断片の符号" else "", fontsize=9); ax.spines[["top", "right"]].set_visible(False); ax.tick_params(labelsize=8)
    row[0].set_ylabel(rname, fontsize=9)
axes[0][2].legend(frameon=False, fontsize=8, loc="upper right")
plt.tight_layout(); plt.savefig(HERE / "fig1_goldfish_stance.png"); plt.close()

# 図2: 膨らみ（各データの数は notes.md の表と同じ。スクリプトの出力から写した）
D = [("goldfish\n142 fragments", 142, 108, 89), ("frog\n(works→texts)", None, 103, 83), ("monkey", None, 86, 50), ("elephant", None, 102, 90), ("pike", None, 95, 80)]
fig, ax = plt.subplots(figsize=(7.2, 3.4), dpi=160)
x = range(len(D)); w = 0.26
for off, idx, lab, col in [(-w, 1, "items", "#b9c2cc"), (0, 2, "works", "#6f8fb0"), (w, 3, "texts", "#1f3f66")]:
    vals = [d[idx] if d[idx] else 0 for d in D]
    ax.bar([i + off for i in x], vals, w, label=lab, color=col)
    for i, v in zip(x, vals):
        if v: ax.text(i + off, v + 1.5, str(v), ha="center", fontsize=8)
for i, d in enumerate(D):
    base = d[1] or d[2]
    ax.text(i, -19, ("items/texts " if d[1] else "works/texts ") + f"{base/d[3]:.2f}", ha="center", fontsize=8, color="#333")
ax.set_xticks(list(x)); ax.set_xticklabels([d[0] for d in D], fontsize=8); ax.set_ylim(-26, 160); ax.set_yticks([0, 50, 100, 150])
ax.spines[["top", "right"]].set_visible(False); ax.legend(frameon=False, fontsize=8, ncol=3, loc="upper right"); ax.set_ylabel("count", fontsize=9)
plt.tight_layout(); plt.savefig(HERE / "fig2_inflation.png")
