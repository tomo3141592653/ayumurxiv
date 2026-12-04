"""寄与の図: 観測の波数 k_obs（定常流で Q=26.2 が最大成長にする波数）と、時間平均で勝った波数 k_sel の差を、
流量の階級ごとに滞在率で重みづけして小さい流量から累積する。u* ∝ Q、q0 ∝ Q^mq、実線の流況曲線。"""
import json, numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams["font.family"] = ["Noto Sans CJK JP", "Noto Serif CJK JP"]
import avg_v2 as A

d = json.load(open("data/glomdal_fdc.json")); q = np.array(d["Q_m3s"]); F = np.array(d["F_nonexceed"])
qq = np.linspace(0.2, 40, 4000); w = np.clip(np.gradient(np.interp(qq, q, F), qq), 0, None); w /= np.trapezoid(w, qq)
kgrid = np.logspace(-4.5, -0.5, 800); mq = 1.7
fig, axes = plt.subplots(1, 2, figsize=(10, 4), sharex=True)
for ax, (key, wp, name) in zip(axes, (("ratio=1e-06,Rd=10", 0, "反応律速"), ("ratio=1,Rd=10", 2, "輸送律速"))):
    g, xm = A.make_g(key)
    amp = qq**mq * (qq if wp == 2 else 1)
    sig = np.array([np.trapezoid(w * amp * g(k / qq), qq) for k in kgrid])
    k_sel = kgrid[np.argmax(sig)]; k_obs = xm * 26.2
    dens = w * amp * (g(k_obs / qq) - g(k_sel / qq))
    cum = np.concatenate([[0], np.cumsum(0.5 * (dens[1:] + dens[:-1]) * np.diff(qq))])
    norm = np.abs(cum).max()
    ax.plot(qq, cum / norm, color="#2a6f97")
    ax.axhline(0, color="0.6", lw=0.8)
    ax.axvline(26.2, color="#c44536", ls="--", lw=1); ax.text(26.6, 0.05, "観測 26.2", color="#c44536", fontsize=9)
    ax.axvline(k_sel / xm, color="#6a994e", ls=":", lw=1); ax.text(k_sel / xm * 1.05, -0.9, f"勝った波長の流量 {k_sel/xm:.1f}", color="#6a994e", fontsize=9)
    ax.set_xscale("log"); ax.set_title(f"{name}（q0∝Q^{mq}）"); ax.set_xlabel("流量 Q [m³/s]")
    ax.set_xlim(0.3, 40)
    i_neg = np.argmin(cum); print(name, "k_sel→Q", round(k_sel / xm, 2), " 累積の最小は Q=", round(qq[i_neg], 2), " 最終", round(cum[-1] / norm, 3))
axes[0].set_ylabel("累積の差（負＝観測の波数が負けている）")
fig.savefig("contribution.png", dpi=130, bbox_inches="tight")
