"""解説記事の図2: 2H+15N の最小の模型（FAD2・Trp2、96状態）で、FAD だけ・Trp だけ・対の準位を並べ、
75–85 MHz の帯に入る遷移（対の一番下と一番上を結ぶ、二つの電子が両方向きを変える遷移）を示す。
使い方: SUBS=1H,14N python fig_levels.py   → fig2_levels_ja.svg/png（FIG_LANG=en で fig2_levels.svg/png）
# no-test: 解説の図を描く使い捨て
"""
import os, sys, numpy as np, scipy.sparse as sp
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
sys.argv = ['x', '2', '2']
src = open('band_trace.py').read(); exec(src[:src.index('N = H.shape[0]')])
w, U = np.linalg.eigh(H.toarray()); N = len(w)
W = np.zeros((N, N))
for a in range(3):
    Ve = U.conj().T @ (V[a] @ U); W += np.abs(Ve) ** 2
def levels(nucs):
    sub = [0.5] + [I for _, I in nucs]; o = [sop(s) for s in sub]; dd = [int(2 * s + 1) for s in sub]
    def p(k, a):
        out = sp.identity(1, format='csr', dtype=complex)
        for j in range(len(sub)): out = sp.kron(out, o[j][a] if j == k else sp.identity(dd[j], format='csr'), format='csr')
        return out
    h = Bz * p(0, 2)
    for n, (T, _) in enumerate(nucs):
        for a in range(3):
            for b in range(3): h = h + T[a, b] * (p(0, a) @ p(1 + n, b))
    return np.linalg.eigvalsh(h.toarray())
eA, eB = levels(A), levels(B)
i, j = np.triu_indices(N, 1); f = np.abs(w[j] - w[i]); st = W[i, j]
band = (f > 75) & (f <= 85)
bk = np.argsort(-st * band)[:8]
ok = np.argsort(-st * (~band))[:6]
EN = os.environ.get('FIG_LANG') == 'en'
INK, MUTED, VERM, GREY = "#222222", "#666666", "#D55E00", "#9a9a9a"
plt.rcParams.update({"font.family": ["DejaVu Sans"] if EN else ["Noto Sans CJK JP"], "svg.fonttype": "path", "font.size": 11,
                     "axes.edgecolor": MUTED, "xtick.color": MUTED, "ytick.color": MUTED, "axes.labelcolor": INK})
fig, ax = plt.subplots(figsize=(5.0, 3.9), dpi=150)
cols = [(0, eA, (f"FAD•−\nspan {eA.max() - eA.min():.1f}" if EN else f"FAD だけ\n幅 {eA.max() - eA.min():.1f}")), (1.15, eB, (f"TrpH•+\nspan {eB.max() - eB.min():.1f}" if EN else f"Trp だけ\n幅 {eB.max() - eB.min():.1f}")),
        (2.6, w, (f"pair\nwidth {w.max() - w.min():.1f}" if EN else f"対\n幅 {w.max() - w.min():.1f}"))]
for x, e, lab in cols:
    for y in e: ax.plot([x - 0.32, x + 0.32], [y, y], color=INK, lw=0.6, alpha=0.6)
    ax.text(x, -52, lab, ha="center", va="top", fontsize=10, color=INK)
for k in ok:
    x = 2.6 - 0.28 + 0.045 * list(ok).index(k)
    ax.annotate("", xy=(x, w[j[k]]), xytext=(x, w[i[k]]), arrowprops=dict(arrowstyle="-|>", color=GREY, lw=1.0))
for n, k in enumerate(bk):
    x = 2.6 + 0.04 + 0.035 * n
    ax.annotate("", xy=(x, w[j[k]]), xytext=(x, w[i[k]]), arrowprops=dict(arrowstyle="-|>", color=VERM, lw=1.2))
ax.text(3.08, 8, ("transitions in 75–85 MHz\n(both electron spins\nchange)" if EN else "75〜85 MHz の帯に入る遷移\n（二つの電子が両方\n向きを変える）"), color=INK, fontsize=9.5, va="center")
ax.plot([2.98, 3.05], [8, 8], color=VERM, lw=2)
ax.text(3.08, -12, ("strong transitions\noutside the band" if EN else "帯の外の強い遷移の例"), color=INK, fontsize=9.5, va="center")
ax.plot([2.98, 3.05], [-12, -12], color=GREY, lw=2)
ax.set_xlim(-0.45, 4.5); ax.set_ylim(-62, 47)
ax.set_xticks([]); ax.set_ylabel("energy (MHz)" if EN else "エネルギー（MHz）")
ax.spines[["top", "right", "bottom"]].set_visible(False)
fig.tight_layout(); out = "fig2_levels" if EN else "fig2_levels_ja"; fig.savefig(out + ".svg"); fig.savefig(out + ".png")
print("帯の強さ/N", st[band].sum() / N, "上位8本の割合", st[bk].sum() / st[band].sum(), "幅", eA.ptp() if hasattr(eA,'ptp') else eA.max()-eA.min(), eB.max()-eB.min(), w.max()-w.min())
