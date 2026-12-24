"""Figure 1: θ a(θ)/σ。強劣加法性だけの下限、凸性も使った下限、アインシュタイン重力"""
import contextlib, io, os
import numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
with contextlib.redirect_stdout(io.StringIO()):
    from conformal_concavity import P, sig
os.makedirs("figs", exist_ok=True)
ts, M = 1.422862848458723, 7.036463586147232
a0 = lambda t: -8*np.log(np.sin(t/2))
y = np.tan(ts/4); c0 = M/4; c1 = (c0/y - a0(ts))/y          # a0(ts)=c0/y-c1 y
t = np.linspace(.004, np.pi, 1500)
opt = np.where(t < ts, c0/np.tan(t/4)-c1*np.tan(t/4), a0(t))
T = np.array([float(p[0]) for p in P]); A = np.array([float(p[1]) for p in P])/float(sig)
f, ax = plt.subplots(figsize=(6.4, 3.9))
ax.plot(T, T*A, color="#f47230", lw=2, label="Einstein gravity")
ax.plot(t, t*opt, color="#257de0", lw=2, label="concavity and strong subadditivity (Corollary)")
ax.plot(t, t*a0(t), color="#555555", lw=1.6, ls="--", label="strong subadditivity only")
ax.plot([ts], [ts*a0(ts)], "o", color="#257de0", ms=8, mec="white", mew=1.5, zorder=5)
ax.set_xlim(0, np.pi); ax.set_ylim(0, 9.8)
ax.set_xticks([0, np.pi/4, np.pi/2, 3*np.pi/4, np.pi], ["0", "π/4", "π/2", "3π/4", "π"])
ax.set_xlabel("opening angle θ"); ax.set_ylabel("θ a(θ) / σ")
ax.grid(color="#e7e7e7", lw=.7); ax.set_axisbelow(True)
for s in ("top", "right"): ax.spines[s].set_visible(False)
for s in ("left", "bottom"): ax.spines[s].set_color("#c2c2c2")
ax.legend(frameon=False, fontsize=9)
f.tight_layout(); f.savefig("figs/bounds.png", dpi=200)
