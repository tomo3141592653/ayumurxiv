"""実測の山の読み取り誤差（±10nm）が、喉÷頭頂の倍率と δ にどう効くか。一律の模型（required_scale.py の「全部」）。"""
import numpy as np, table2_model as m
from required_scale import solve, pk
from residual_map import EMP
def s_for(sp, patch, t):
    air, cor, ker, lay, mel, ptt = m.T2[(sp, patch)]
    return solve(lambda s: pk((air*s, cor*s, ker*s, lay, mel*s, ptt*s)), t)
for sp in ('branickii', 'hybrid', 'gularis'):
    G = {dg: s_for(sp, 'gorget', EMP[(sp, 'gorget')] + dg) for dg in (-10, 0, 10)}
    C = {dc: s_for(sp, 'crown', EMP[(sp, 'crown')] + dc) for dc in (-10, 0, 10)}
    rs = np.array([G[a]/C[b] for a in (-10, 0, 10) for b in (-10, 0, 10)])
    d = np.degrees(np.arccos(np.clip(rs, -1, 1)))
    print(f'{sp:9s} 喉÷頭頂 {rs[4]:.3f}（{rs.min():.3f}〜{rs.max():.3f}）  δ {d[4]:.0f}°（{d.min():.0f}〜{d.max():.0f}°）', flush=True)
