"""Figure 1 of the paper: the disk with a dent and a bump, and T^2 D(T) for two profiles on a straight line."""
import os

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from weak_coupling import disk_curve, extra_length, line_cross

if __name__ == "__main__":
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.2, 3.8), gridspec_kw={"width_ratios": [1, 1.45]})
    phi = np.linspace(0, 2 * np.pi, 2001)
    xb, _ = disk_curve(phi, 0.25, 0.0, 0.5)
    xd, _ = disk_curve(phi, -0.25, np.pi, 0.5)
    r = np.hypot(*xb) * np.hypot(*xd)  # dent and bump together (supports are disjoint)
    ax1.fill(r * np.cos(phi), r * np.sin(phi), color="#d9dde3", ec="k", lw=1.2)
    ax1.plot(np.cos(phi), np.sin(phi), color="k", lw=0.7, ls=(0, (3, 3)))
    ax1.annotate("bump $a$", (1.13, 0.0), (1.05, 0.75), fontsize=10, arrowprops=dict(arrowstyle="-", lw=0.6))
    ax1.annotate("dent, filled by $b$", (-0.87, 0.0), (-1.45, 0.95), fontsize=10, arrowprops=dict(arrowstyle="-", lw=0.6))
    ax1.text(0, -0.1, "$A=C\\cup a$", ha="center", fontsize=11)
    ax1.set_aspect("equal")
    ax1.set_xlim(-1.5, 1.6)
    ax1.set_ylim(-1.25, 1.25)
    ax1.axis("off")

    h, w = 0.5, 1.0
    dl = extra_length(h, w)
    Ts = np.geomspace(2.5, 100, 40)
    same = np.array([sum(line_cross(h, w, h, w, T)) for T in Ts])
    opp = np.array([-sum(line_cross(-h, w, h, w, T)) for T in Ts])
    ax2.axhline(0, color="k", lw=0.6)
    ax2.plot(Ts, Ts**2 * same, color="#1f5fa8", lw=1.8, label="two bumps")
    ax2.plot(Ts, Ts**2 * opp, color="#b8372e", lw=1.8, label="dent and bump")
    for s in (1, -1):
        ax2.axhline(s * 2 * dl * dl, color="gray", lw=0.9, ls="--")
    ax2.text(2.6, 2 * dl * dl + 0.012, r"$\pm 2\,\delta\ell^2$ (far field)", color="gray", fontsize=9)
    ax2.set_xscale("log")
    ax2.set_xlabel("distance $T$")
    ax2.set_ylabel(r"$T^2\,\mathcal{D}$   [units of $\lambda/16\pi^2$]")
    ax2.legend(frameon=False, loc="upper right")
    for sp in ("top", "right"):
        ax2.spines[sp].set_visible(False)
    fig.tight_layout()
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "figs", "fig1.png")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    fig.savefig(out, dpi=200)
    print("wrote", os.path.normpath(out))
