"""図1: Glomdal の流況曲線と、各仮説が選ぶ流量、観測の scallop の流量。"""
import pathlib
import json

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

fig, axes = plt.subplots(1, 2, figsize=(10, 4), sharey=True)
import lambda_cm as LC

NU = LC.NU
kk = np.logspace(-0.5, 3.5, 900)
ALPHA = 3e-6


def selections(fname, mq):
    qq, w = LC.flow(fname)
    us = LC.ustar(qq, "A")
    q0 = qq**mq
    sig = np.array([np.sum(w * q0 * us / NU * LC.S(k * NU / us, ALPHA / us)) for k in kk])
    lam = 2 * np.pi / kk[np.argmax(sig)]
    sub = slice(None, None, 20)
    lam_star = np.array([2 * np.pi / kk[np.argmax(LC.S(kk * NU / u, ALPHA / u))] for u in us[sub]])
    o = np.argsort(lam_star)
    lin = float(np.interp(lam, lam_star[o], qq[sub][o]))
    h1 = float(np.sum(w * q0 * qq) / np.sum(w * q0))
    bound = json.load(open("data/partition_monotone_R100.json"))
    return lin, h1


marks = {}
for fname, label, mq in (("glomdal_fdc.json", "実線", 1.7), ("glomdal_fdc_glacier.json", "氷河補正", 2.0)):
    lin, h1 = selections(fname, mq)
    b = json.load(open("data/partition_monotone_R100.json"))[f"{label} α=3e-06"]["best"]["Q2"]
    marks[label] = dict(lin=lin, h1=h1, bound=b)
    print(label, {k: round(v, 1) for k, v in marks[label].items()})
for ax, (fname, label, title) in zip(axes, (("glomdal_fdc.json", "実線", "Measured flow-duration curve (1983–85)"),
                                             ("glomdal_fdc_glacier.json", "氷河補正", "Corrected for past glacier melt"))):
    d = json.load(open(f"data/{fname}"))
    q, F = np.array(d["Q_m3s"]), np.array(d["F_nonexceed"])
    ax.plot(q, 100 * (1 - F), color="#333333", lw=2)
    ax.axvspan(26.2 - 8.9, 26.2 + 8.9, color="#d9a441", alpha=0.25, lw=0)
    ax.axvline(26.2, color="#b5761b", lw=2)
    ax.text(26.6, 30, "scallops\n26.2 ± 8.9", color="#8a5a12", fontsize=9)
    m = marks[label]
    for key, col, txt in (("lin", "#2f6db5", "averaged linear instability"),
                          ("h1", "#5b9a4a", "dissolution-weighted mean"),
                          ("bound", "#8e44ad", "upper bound under measured partition (R ≤ 100)")):
        ax.axvline(m[key], color=col, lw=1.8, ls="--", label=f"{txt}: {m[key]:.1f}")
    ax.legend(loc="lower left", fontsize=8, frameon=True)
    ax.set_yscale("log")
    ax.set_ylim(0.1, 100)
    ax.set_xlim(0, 40)
    ax.set_xlabel("discharge Q (m³ s⁻¹)")
    ax.set_title(title, fontsize=10)
    ax.grid(alpha=0.2)
axes[0].set_ylabel("time exceeded (%)")
fig.tight_layout()
pathlib.Path("paper").mkdir(exist_ok=True)
fig.savefig("paper/fig1_selection.png", dpi=160)
print("ok")
