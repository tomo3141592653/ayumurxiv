"""同時格子探索の最小の設定（metric_ci_at_min.py の BEST、喉の窓 1000nm）に、寸法の誤差（相対 s、部位間の相関 ρ）と
実測の読み取りの誤差（σ=7nm）を同時に重ねる。metric_ci_joint.py は補正なしの模型での幅だった（そこで書いた留保の答え）。"""
import numpy as np
import table2_model as m
from residual_map import EMP
from joint_search import lobe, lams
n_orig = m.n_mel
n600 = n_orig(600.0).real
BEST = {'branickii': (1.75, 1.0, 0.0, 1.0), 'hybrid': (1.55, 1.0, 1.0, 0.0), 'gularis': (1.55, 1.0, 1.0, 1.0)}  # n600, fa, 皮層, 上の板
P = ('gorget', 'crown', 'tail'); HI = {'gorget': 1000}; DIMS = (0, 1, 2, 4, 5); N = 300
def refl_fast(layers, dn):
    L = np.asarray(lams, float); nk = m.n_ker(L); nm = n_orig(L) + dn
    a, b, c, d = (np.ones_like(L, complex), np.zeros_like(L, complex), np.zeros_like(L, complex), np.ones_like(L, complex))
    for kind, th, fa in layers:
        n = nk if kind == 'k' else (nm if kind == 'm' else fa*1 + (1-fa)*nm)
        dl = 2*np.pi*n*th/L; cs_, sn = np.cos(dl), np.sin(dl)
        a, b, c, d = a*cs_ + b*1j*n*sn, a*1j*sn/n + b*cs_, c*cs_ + d*1j*n*sn, c*1j*sn/n + d*cs_
    B = a + b*nk; C = c + d*nk
    return np.abs((B - C)/(B + C))**2
def build(v, fa, cs, pt):
    air, cor, ker, lay, mel, ptt = v
    top = (2*mel + air) + pt*(ptt - (2*mel + air))
    return m.stack(air, max(cs*cor, 0.001), ker, int(lay), mel, top, fa=fa, fa_top=fa)
# 検算: 揺らさないとき、最小の値（1.094/1.142/1.077 付近）に戻るか
for sp, (n, fa, cs, pt) in BEST.items():
    m.n_mel = lambda l, dn=n - n600: n_orig(l) + dn
    ref = {p: lobe(m.refl(lams, build(m.T2[(sp, p)], fa, cs, pt)), hi=HI.get(p, 800))[0] for p in P}
    m.n_mel = n_orig
    fast = {p: lobe(refl_fast(build(m.T2[(sp, p)], fa, cs, pt), n - n600), hi=HI.get(p, 800))[0] for p in P}
    assert all(abs(ref[p] - fast[p]) < 1e-6 for p in P)
    q = {p: fast[p]/EMP[(sp, p)] for p in P}
    print(f'{sp} 揺らさない値 {q["gorget"]/np.sqrt(q["crown"]*q["tail"]):.3f}', flush=True)
rng = np.random.default_rng(11)
for srel in (0.05, 0.10):
    for rho in (0.0, 0.5):
        pr = []; out = []
        for sp, (n, fa, cs, pt) in BEST.items():
            v = []
            for _ in range(N):
                common = rng.standard_normal(len(DIMS)); q = {}
                for p in P:
                    d = list(m.T2[(sp, p)]); own = rng.standard_normal(len(DIMS))
                    for k, i in enumerate(DIMS): d[i] *= 1 + srel*(np.sqrt(rho)*common[k] + np.sqrt(1-rho)*own[k])
                    q[p] = lobe(refl_fast(build(d, fa, cs, pt), n - n600), hi=HI.get(p, 800))[0]/(EMP[(sp, p)] + 7*rng.standard_normal())
                v.append(q['gorget']/np.sqrt(q['crown']*q['tail']))
            v = np.array(v); pr.append(np.mean(v <= 1.024))
            out.append(f'{sp} {np.median(v):.3f} [{np.percentile(v,2.5):.3f},{np.percentile(v,97.5):.3f}] 線の下 {pr[-1]:.1%}')
        two = pr[0]*pr[1]*(1-pr[2]) + pr[0]*(1-pr[1])*pr[2] + (1-pr[0])*pr[1]*pr[2] + pr[0]*pr[1]*pr[2]
        print(f's={srel:.0%} ρ={rho:.1f}  ' + '  '.join(out) + f'  3羽中2羽以上 {two:.1%}', flush=True)
