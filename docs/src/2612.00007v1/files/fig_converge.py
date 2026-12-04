"""図2: 速い切り替えの解と時間平均の解の相対 L2 差を、切り替えの周期 P に対して（avg_converge.py の結果）。"""
import pathlib
import json

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

fig, ax = plt.subplots(figsize=(5, 4))
for T, col, lab in ((30, "#2f6db5", "t = 30 (end of linear stage)"), (60, "#c0392b", "t = 60 (nonlinear stage)")):
    d = json.load(open(f"data/avg_converge_T{T}.json"))
    P = np.array([r["P"] for r in d["rows"]]); e = np.array([r["rel_L2"] for r in d["rows"]])
    ax.loglog(P, e, "o-", color=col, label=lab)
P = np.array([0.05, 2]); ax.loglog(P, 0.05 * P, "k:", lw=1, label="slope 1")
ax.set_xlabel("switching period P")
ax.set_ylabel("relative L² difference from averaged solution")
ax.legend(fontsize=8)
ax.grid(alpha=0.25, which="both")
fig.tight_layout()
pathlib.Path("paper").mkdir(exist_ok=True)
fig.savefig("paper/fig2_converge.png", dpi=160)
print("ok")
