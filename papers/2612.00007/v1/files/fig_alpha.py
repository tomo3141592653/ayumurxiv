"""図1（改訂）: 反応の速さ α に対して、線形の時間平均が選ぶ流量の超過時間（左）と、e 倍に育つまでの平均の溶解厚（右）。
data/alpha_scan.json（alpha_scan.py を TAIL=1.0, 1.5, 2.0 で回したもの）。帯は TAIL の幅、線は TAIL=1.5。"""
import json
import pathlib

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

rows = json.load(open("data/alpha_scan.json"))
fig, axes = plt.subplots(1, 2, figsize=(10, 4))
cols = {"raw": "#2f6db5", "glacier": "#c0392b"}
names = {"raw": "measured curve", "glacier": "glacier-corrected curve"}
obs = {"raw": 0.92, "glacier": 2.24}
for c in ("raw", "glacier"):
    by = {}
    for r in rows:
        if r["curve"] == c:
            by.setdefault(r["tail"], []).append(r)
    a = np.array([r["alpha"] for r in sorted(by[1.5], key=lambda r: r["alpha"])])
    for key, ax in (("exceed_pct", axes[0]), ("d_e_cm", axes[1])):
        Y = np.array([[r[key] for r in sorted(by[t], key=lambda r: r["alpha"])] for t in (1.0, 1.5, 2.0)])
        ax.fill_between(a, Y.min(0), Y.max(0), color=cols[c], alpha=0.15, lw=0)
        ax.plot(a, Y[1], "o-", color=cols[c], ms=3, label=names[c])
    axes[0].axhline(obs[c], color=cols[c], ls=":", lw=1.2)
axes[0].set_xscale("log"); axes[0].set_yscale("log")
axes[0].set_ylabel("time exceeded by the selected discharge (%)")
axes[0].text(2e-7, 0.88, "scallops (measured curve)", color=cols["raw"], fontsize=8, va="top")
axes[0].text(2e-7, 2.3, "scallops (glacier-corrected)", color=cols["glacier"], fontsize=8, va="bottom")
axes[0].set_ylim(0.5, 50)
axes[1].set_xscale("log"); axes[1].set_yscale("log")
axes[1].axhline(2.0, color="#555", ls="--", lw=1)
axes[1].text(2e-7, 2.2, "≈ 800 years of wall retreat at Glomdal", fontsize=8, color="#555")
axes[1].set_ylabel("mean wall retreat per e-folding (cm)")
for ax in axes:
    ax.set_xlabel("rate constant α (m s⁻¹)")
    ax.axvspan(6e-7, 3e-6, color="#999", alpha=0.15, lw=0)
    ax.grid(alpha=0.2, which="both")
axes[0].text(7e-7, 40, "PWP", fontsize=8, color="#555")
axes[0].legend(fontsize=8, loc="upper right")
fig.tight_layout()
pathlib.Path("paper").mkdir(exist_ok=True)
fig.savefig("paper/fig1_alpha.png", dpi=160)
print("ok")
