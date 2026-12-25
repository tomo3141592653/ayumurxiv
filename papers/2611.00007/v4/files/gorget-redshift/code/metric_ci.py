"""主な指標 喉の(模型÷実測)÷頭頂と尾の(模型÷実測)の幾何平均 の、実測の読み取りの不確かさによる幅。
実測の重心（EMP）を独立に正規分布 σ=7nm（baseline.md の ±4〜10nm の中ほど）で揺らす。模型の重心は固定（ratio_gm_vis.py の補正なし）。"""
import math, numpy as np
import table2_model as m
from residual_map import EMP
from ratio_gm_vis import cen_vis, lams
rng = np.random.default_rng(0)
SP = ('branickii', 'hybrid', 'gularis'); P = ('gorget', 'crown', 'tail')
mod = {(s, p): cen_vis(m.refl(lams, m.stack(*m.T2[(s, p)]))) for s in SP for p in P}
for sigma in (5, 7, 10):
    out = []
    for s in SP:
        v = []
        for _ in range(20000):
            e = {p: EMP[(s, p)] + rng.normal(0, sigma) for p in P}
            q = {p: mod[(s, p)]/e[p] for p in P}
            v.append(q['gorget']/math.sqrt(q['crown']*q['tail']))
        v = np.array(v)
        out.append(f"{np.median(v):.3f} [{np.percentile(v,2.5):.3f}, {np.percentile(v,97.5):.3f}] 1.024以下 {np.mean(v<=1.024)*100:.2f}%")
    print(f'σ={sigma}nm: ' + ' | '.join(out), flush=True)
