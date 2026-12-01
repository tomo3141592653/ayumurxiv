"""同時格子探索（joint_search.py --gorget-hi 1000）で最小になった設定で、実測の読み取り誤差（σ=7nm）を指標に伝える。"""
import sys, numpy as np
sys.argv = ['x', '--gorget-hi', '1000']
import joint_search as J
from residual_map import EMP
n600 = J.n_orig(600.0).real
BEST = {'branickii': (1.75, 1.0, 0.0, 1.0), 'hybrid': (1.55, 1.0, 1.0, 0.0), 'gularis': (1.55, 1.0, 1.0, 1.0)}  # n600, fa, 皮層, 上の板
rng = np.random.default_rng(0)
for sp, (n, fa, cs, pt) in BEST.items():
    c = J.cents(sp, n - n600, fa, cs, pt); mod = {p: c[p][0] for p in J.P}
    e = {p: EMP[(sp, p)] + 7*rng.standard_normal(20000) for p in J.P}
    v = (mod['gorget']/e['gorget'])/np.sqrt((mod['crown']/e['crown'])*(mod['tail']/e['tail']))
    print(f'{sp:9s} 中央 {np.median(v):.3f}  95% [{np.percentile(v,2.5):.3f}, {np.percentile(v,97.5):.3f}]  1.024以下 {np.mean(v<=1.024):.2%}')
