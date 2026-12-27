"""Figure 1: kappa_3(beta+iT)/(4(3 beta)^{-c}) along rays T=t*theta, beta=3/4, c=60.
Compile first: g++ -O2 -std=c++17 -o kappa3 kappa3.cpp ; then: python figure.py"""
import subprocess
from concurrent.futures import ThreadPoolExecutor
import numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
b, c, h = .75, 60, 2.9
rng = np.random.default_rng(1227); t = np.linspace(0, 12, 241)
e1, e2 = np.array([1, -1, 0]) / 2**.5, np.array([1, 1, -2]) / 6**.5      # orthonormal basis of sum T=0
angles = rng.uniform(0, np.pi, 5)
def run(th, h=h):
    s = "\n".join("%.12f %.12f %.12f" % tuple(x * th) for x in t)
    return np.loadtxt(subprocess.run(["./kappa3", str(b), str(c), str(h)], input=s, capture_output=True, text=True, check=True).stdout.splitlines())
plt.rcParams.update({"font.family": "serif", "font.size": 10, "mathtext.fontset": "cm"})
fig, ax = plt.subplots(figsize=(6.3, 3.9)); out = []
dirs = [np.cos(a) * e1 + np.sin(a) * e2 for a in angles]
with ThreadPoolExecutor(2) as ex:                                           # two processes at a time
    res = list(ex.map(run, dirs)); fr = ex.submit(run, e1); fr2 = ex.submit(run, e1, 2.6); r_e, r_e2 = fr.result(), fr2.result()
for k, (a, th, r) in enumerate(zip(angles, dirs, res)):
    m = np.hypot(r[:, 3], r[:, 4]); out.append((a, th, m, r[:, 5]))
    ax.plot(t, m, color="#7a9aa6", lw=1, label="five random directions" if k == 0 else None)
r = r_e; mx = np.hypot(r[:, 3], r[:, 4]); r2 = r_e2; print("change of the cutoff 2.6 -> 2.9:", abs(r2[:, 3] / r[:, 3] - 1).max())
ax.plot(t, mx, color="#b3401f", lw=2, label=r"$T=(t,-t,0)/\sqrt{2}$")
d = np.abs(np.array([(3*b*b + x*x/2) for x in t]) / (3*b))**(-c)
ax.plot(t, d, "k:", lw=1.2, label=r"dual term $(e_2(y)/3\beta)^{-c}$")
lev = 1 + (3*b / (1 + 2*b*b))**c
ax.axhline(1, color="k", lw=.7, ls="--"); ax.axhline(lev, color="#b3401f", lw=.7, ls="--")
ax.axvline((6*b*(1-b))**.5, color="k", lw=.5, alpha=.5)
ax.text(11.9, 1.35, "plateau", ha="right"); ax.text(11.9, lev*1.5, r"$1+\left(3\beta/(1+2\beta^2)\right)^{c}$", ha="right", color="#b3401f")
ax.set_yscale("log"); ax.set_ylim(.2, 1e8); ax.set_xlim(0, 12)
ax.set_xlabel(r"$|T|=(T_1^2+T_2^2+T_3^2)^{1/2}$"); ax.set_ylabel(r"$|\kappa_3(\beta+iT)|\,/\,4(3\beta)^{-c}$")
ax.legend(frameon=False, loc="upper right"); fig.tight_layout(); fig.savefig("../fig1.pdf"); fig.savefig("../fig1.png", dpi=160)
for a, th, m, H in out: print("theta", th.round(4), "last t with |ratio-1|>0.05:", t[np.abs(m - 1) > .05].max(), " max for t>4:", m[t > 4].max().round(3))
print("exceptional direction: min, max for t>4", mx[t > 4].min(), mx[t > 4].max(), "level", lev)
