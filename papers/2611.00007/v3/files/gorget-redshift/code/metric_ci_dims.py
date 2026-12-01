"""主な指標の、模型の寸法（表2）の不確かさによる幅。各羽毛・各寸法を独立に相対 s で揺らす（層の数は固定）。実測は固定。"""
import numpy as np
import table2_model as m
from residual_map import EMP
from ratio_gm_vis import cen_vis, lams
rng = np.random.default_rng(1)
SP=('branickii','hybrid','gularis'); P=('gorget','crown','tail')
def metric(mod, s):
    r = {p: mod[(s,p)]/EMP[(s,p)] for p in P}
    return r['gorget']/np.sqrt(r['crown']*r['tail'])
N=200
for srel in (0.05, 0.10):
    vals = {s: [] for s in SP}
    for _ in range(N):
        mod = {}
        for s in SP:
            for p in P:
                d = list(m.T2[(s,p)])
                for i in (0,1,2,4,5): d[i] *= 1 + srel*rng.standard_normal()
                mod[(s,p)] = cen_vis(m.refl(lams, m.stack(*d)))
        for s in SP: vals[s].append(metric(mod, s))
    print(f's={srel:.0%}', '  '.join(f'{s} {np.median(v):.3f} [{np.percentile(v,2.5):.3f},{np.percentile(v,97.5):.3f}] ≤1.024:{np.mean(np.array(v)<=1.024):.1%}' for s,v in vals.items()))
