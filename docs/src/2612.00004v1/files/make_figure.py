"""Figure 1: how the claim is worded, by period (142 fragments coded by a second model).
Reads seconds_candidates.csv and stance_codex.jsonl; writes fig1_stance.png.
"""
import csv, json
from collections import Counter
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE / "seconds_candidates.csv", encoding="utf-8")))
st = {}
for l in open(HERE / "stance_codex.jsonl", encoding="utf-8"):
    d = json.loads(l); st[d["n"]] = d
BINS = [("1990s", 1990, 1999), ("2000s", 2000, 2009), ("2010s", 2010, 2019), ("2020s", 2020, 2029)]
ORDER = ["hearsay", "assertion", "figurative", "denial", "question"]
COL = {"hearsay": "#9aa5b1", "assertion": "#c0392b", "figurative": "#e0a030", "denial": "#2a7f62", "question": "#5b7fbf"}
LAB = {"hearsay": "hearsay (\"it is said\")", "assertion": "plain assertion", "figurative": "figure of speech", "denial": "denial (\"myth\")", "question": "question"}
out = {}
for name, a, b in BINS:
    c = Counter()
    for i, r in enumerate(rows):
        y = r["year"]
        if not (y and y.isdigit() and a <= int(y) <= b): continue
        d = st.get(i + 1)
        if d and d["topic"] == "memory" and d["stance"] in ORDER:
            c[d["stance"]] += 1
    out[name] = c
fig, ax = plt.subplots(figsize=(7.2, 3.6), dpi=160)
bottom = [0] * len(BINS)
for s in ORDER:
    vals = [out[n][s] for n, _, _ in BINS]
    ax.bar([n for n, _, _ in BINS], vals, bottom=bottom, color=COL[s], label=LAB[s], width=0.62, edgecolor="white", linewidth=1.2)
    for j, v in enumerate(vals):
        if v >= 3: ax.text(j, bottom[j] + v / 2, str(v), ha="center", va="center", color="white", fontsize=9)
    bottom = [x + y for x, y in zip(bottom, vals)]
for j, t in enumerate(bottom): ax.text(j, t + 0.6, f"n={t}", ha="center", fontsize=8, color="#444")
ax.set_ylabel("fragments (memory claim, year known)", fontsize=9)
ax.spines[["top", "right"]].set_visible(False)
ax.legend(frameon=False, fontsize=8, loc="upper right")
plt.tight_layout()
plt.savefig(HERE / "fig1_stance.png")
print({k: dict(v) for k, v in out.items()})
