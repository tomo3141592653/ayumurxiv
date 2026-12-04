"""二流量（平水 Q=1 が 1−p、洪水 Q=r が p）で、時間平均の成長率が選ぶ波長を相図にする。
選ばれた波数 k を「定常流でその波数が最大成長になる流量」Q2 に直し、log(Q2)/log(r)（0=平水、1=洪水）で塗る。
成長率の形は自分の解（data/claudin_scan_v1.json、R_d=10）。未飽和度は平水と洪水で同じ（Δc 一定）。"""
import numpy as np, matplotlib, matplotlib.ticker
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams["font.family"] = ["Noto Sans CJK JP", "Noto Serif CJK JP"]
import avg_v2 as A

rs = np.geomspace(1.2, 20, 60)
ps = np.geomspace(1e-3, 0.9, 60)
ks = np.geomspace(1e-5, 1e-1, 1500)
fig, axes = plt.subplots(1, 2, figsize=(10, 4.2), sharey=True)
for ax, (key, wp, name) in zip(axes, (("ratio=1e-06,Rd=10", 0, "反応律速（重み Δc）"), ("ratio=1,Rd=10", 2, "輸送律速（重み Q²Δc）"))):
    g, xm = A.make_g(key)
    Z = np.zeros((ps.size, rs.size))
    for j, r in enumerate(rs):
        for i, p in enumerate(ps):
            s = (1 - p) * g(ks / xm * xm) * 1 + p * r**wp * g(ks / r)
            kk = ks[np.argmax(s)]
            Z[i, j] = np.log(kk / xm) / np.log(r)
    im = ax.pcolormesh(rs, ps, Z, vmin=0, vmax=1, cmap="viridis", shading="auto")
    ax.contour(rs, ps, Z, levels=[0.5], colors="w")
    ax.set_xscale("log"); ax.set_yscale("log"); ax.set_xticks([1.5, 2, 5, 10, 20]); ax.set_xticklabels(["1.5", "2", "5", "10", "20"]); ax.xaxis.set_minor_formatter(matplotlib.ticker.NullFormatter()); ax.plot([10], [0.015], "r*", ms=12); ax.annotate("Glomdal の洪水", (10, 0.015), (3, 0.004), color="w", arrowprops=dict(color="w", arrowstyle="->")); ax.set_xlabel("洪水の流量 / 平水の流量 r"); ax.set_title(name)
axes[0].set_ylabel("洪水の時間割合 p")
fig.colorbar(im, ax=axes, label="log Q2 / log r（0=平水の波長、1=洪水の波長）")
fig.savefig("phase_two_flow.png", dpi=130, bbox_inches="tight")
print("saved")
