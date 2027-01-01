"""図2: SC 格子の同じ n の差 ln(C_71/C_K) を 1/n に対して描く。
(a) 7交点: 乱数ごとの平均と標準誤差、a+b/n の外挿（破線）、球の鎖の値（n≥2^20、1/n=0 の白抜きの四角）。
(b) 8交点: 8_1・8_19・8_20・8_21（点線は a+b/√n の外挿）。二項の模型の予言（固定済み）を 1/n=0 に誤差棒つきで置く（8_21 は理想鎖で 3_1#4_1 と見分けられず予言なし）。
使い方: code/ で uv run --no-project --with numpy --with matplotlib python fig_sc.py"""
import glob, math, os, statistics as st
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, numpy as np
import stitch as S
SEEDS = ['61', '62', '63', '64', '65', '66', '67', '68']  # 7_1・8_20 は8本、ほかは61〜64（diff は同じ乱数どうしを組む）
BEAD = {'7_2': -0.632, '7_3': -0.346, '7_4': +0.441, '7_5': -0.488, '7_6': -0.552, '7_7': +0.446}  # cant7.py
# 理想鎖の値は自分の数え上げ（N=260、78万個、ideal_count.py）で揃える。研究ノート 1/1 08:55。
# 事前に固定した予言（Xiong の値）は 8_1 2.11±0.38、8_19 −0.13±0.21
PRED = {'8_1': (2.28, 0.06), '8_19': (-0.12, 0.05), '8_20': (-0.43, 0.06), '8_21': (0.56, 0.08)}  # 8_21 は格子の値を見たあとで数えた理想鎖の値  # N=260・520 の平均、7交点合計が基準
COL = ['#2a6fdb', '#1a9e77', '#d95f02', '#7570b3', '#c2185b', '#8c6d1f']

def curves(k):
    out = []
    for s in SEEDS:
        if len(glob.glob('runs/u_%s_*_s%s.lng' % (k, s))) >= 7:
            out.append(S.stitch_windows(k, 'runs/u_%s_*_s%s.lng' % (k, s)))
    return out

R = {'7_1': curves('7_1')}
def diff(k):
    B = curves(k); m = min(len(R['7_1']), len(B))
    pairs = list(zip(R['7_1'][:m], B[:m]))
    nmax = min(min(max(a), max(b)) for a, b in pairs) // 100 * 100
    ns = np.arange(400, nmax + 1, 100)
    d = np.array([[a[n] - b[n] for n in ns] for a, b in pairs])
    return ns, d

def panel(ax, ks, ref, title):
    labels = []
    for i, k in enumerate(ks):
        ns, d = diff(k); x = 1 / ns
        mu = d.mean(0); se = d.std(0, ddof=1) / math.sqrt(len(d)) if len(d) > 1 else 0 * mu
        c = COL[i]
        ax.fill_between(x, mu - se, mu + se, color=c, alpha=.18, lw=0)
        ax.plot(x, mu, '-', color=c, lw=1.6)
        X = np.c_[np.ones_like(x), x]; a, b = np.linalg.lstsq(X, mu, rcond=None)[0]
        xx = np.array([0, x.min()]); ax.plot(xx, a + b * xx, '--', color=c, lw=1)
        X2 = np.c_[np.ones_like(x), np.sqrt(x)]; a2_, b2_ = np.linalg.lstsq(X2, mu, rcond=None)[0]
        xs = np.linspace(0, x.min(), 40); ax.plot(xs, a2_ + b2_ * np.sqrt(xs), ':', color=c, lw=1)
        if k in ref:
            v = ref[k]
            if isinstance(v, tuple):
                ax.errorbar([0], [v[0]], yerr=[v[1]], fmt='D', ms=5, mfc='white', mec=c, ecolor=c, capsize=2, lw=1, zorder=5, clip_on=False)
            else:
                ax.plot([0], [v], 's', ms=6, mfc='white', mec=c, mew=1.4, zorder=5, clip_on=False)
        labels.append([mu[0], '$%s_{%s}$ (%d)' % (k.split('_')[0], k.split('_')[1], len(d)), x.max()])
    lo, hi = ax.get_ylim(); gap = (hi - lo) * 0.045
    labels.sort()
    for j in range(1, len(labels)):
        labels[j][0] = max(labels[j][0], labels[j - 1][0] + gap)
    for y, t, x0 in labels:
        ax.annotate(t, (x0, y), xytext=(4, -3), textcoords='offset points', fontsize=7.5, color='#222')
    ax.set_xlim(0, 0.0029); ax.set_xticks([0, 1/2000, 1/1000, 1/500, 1/400]); ax.set_xticklabels(['0', '1/2000', '1/1000', '1/500', '1/400'], fontsize=7)
    ax.set_xlabel('1 / n'); ax.set_title(title, fontsize=9, loc='left'); ax.spines[['top', 'right']].set_visible(False)
    ax.axhline(0, color='#bbb', lw=.6, zorder=0); ax.tick_params(labelsize=7)

fig, (a1, a2) = plt.subplots(1, 2, figsize=(8.4, 3.6), dpi=200)
panel(a1, ['7_2', '7_3', '7_4', '7_5', '7_6', '7_7'], BEAD, '(a) seven crossings')
a1.set_ylabel(r'$\ln(C_{7_1}/C_K)$ at equal $n$')
a1.plot([], [], 's', mfc='white', mec='#444', label='bead chain, $n\\geq 2^{20}$'); a1.plot([], [], '--', color='#444', lw=1, label='$a+b/n$ fit'); a1.plot([], [], ':', color='#444', lw=1, label='$a+b/\\sqrt{n}$ fit'); a1.legend(fontsize=7, frameon=False, loc='upper left')
panel(a2, ['8_1', '8_19', '8_20', '8_21'], PRED, '(b) eight crossings')
a2.errorbar([], [], yerr=[], fmt='D', mfc='white', mec='#444', ecolor='#444', label='two-term prediction'); a2.legend(fontsize=7, frameon=False, loc='center left')
fig.tight_layout(); out = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'paper', 'fig_sc_ratios.png'); fig.savefig(out); print(os.path.abspath(out))
