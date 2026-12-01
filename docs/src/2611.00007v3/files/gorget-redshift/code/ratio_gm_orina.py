"""主な指標（ratio_gm_vis.py と同じ）で、斜めの切片の候補を C. orina の δ を借りて計算する。
層の寸法を cosδ 倍（喉 26°・頭頂 14°・尾 0° と 14° の2通り）。空気の粒も一律に縮める簡略版。"""
import math, numpy as np
import table2_model as m
from residual_map import EMP
from ratio_gm_vis import cen_vis, lams
def scaled(sp, p, deg):
    s = math.cos(math.radians(deg)); air, cor, ker, lay, mel, ptt = m.T2[(sp, p)]
    return cen_vis(m.refl(lams, m.stack(air*s, cor*s, ker*s, lay, mel*s, ptt*s)))
for tail_deg in (0, 14):
    D = {'gorget': 26, 'crown': 14, 'tail': tail_deg}
    out = []
    for sp in ('branickii', 'hybrid', 'gularis'):
        q = {p: scaled(sp, p, D[p])/EMP[(sp, p)] for p in D}
        out.append(f"{q['gorget']/math.sqrt(q['crown']*q['tail']):.3f}")
    print(f'喉26°・頭頂14°・尾{tail_deg}°: ' + ' / '.join(out), flush=True)
