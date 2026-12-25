"""ratio_gm.py と同じ指標で、主なローブを「400〜800nm でいちばん高い山」とその半値幅の重心に固定する。
層の少ない尾で全体の最大が紫外へ飛ぶ不具合（gularis 尾 型I で 336nm）を避ける。全模型に同じ決め方を当てる。"""
import math, numpy as np
import table2_model as m
from residual_map import EMP
import anatobird_style as A
lams = np.arange(300, 1301, 2.0)
def cen_vis(R):
    win = (lams >= 400) & (lams <= 800)
    i = int(np.flatnonzero(win)[np.argmax(R[win])]); h = R[i]/2; a = b = i
    while a > 0 and R[a-1] > h: a -= 1
    while b < len(R)-1 and R[b+1] > h: b += 1
    w = R[a:b+1]; return float((lams[a:b+1]*w).sum()/w.sum())
n_orig = m.n_mel
SP = ('branickii', 'hybrid', 'gularis')
def metric(fn):
    out = []
    for sp in SP:
        q = {p: fn(sp, p)/EMP[(sp, p)] for p in ('gorget', 'crown', 'tail')}
        out.append(q['gorget']/math.sqrt(q['crown']*q['tail']))
    return ' / '.join(f'{x:.3f}' for x in out)
def base(sp, p): return cen_vis(m.refl(lams, m.stack(*m.T2[(sp, p)])))
def comb(sp, p):
    air, cor, ker, lay, mel, ptt = m.T2[(sp, p)]
    m.n_mel = lambda l: 1.55 + 23700/l**2 - 1j*0.56*np.exp(-l/270)
    c = cen_vis(m.refl(lams, m.stack(air, 0.001, ker, lay, mel, 2*mel+air, fa=1.0, fa_top=1.0))); m.n_mel = n_orig; return c
def noker(sp, p):
    air, cor, ker, lay, mel, ptt = m.T2[(sp, p)]
    return cen_vis(m.refl(lams, m.stack(air, cor, 0.001, lay, mel, ptt)))
A.lams = lams
print('補正なし                 ', metric(base), flush=True)
print('伸び以外を併用            ', metric(comb), flush=True)
for t in ('I', 'II', 'III'):
    print(f'体積分率の型{t:3s}（共通）   ', metric(lambda sp, p: cen_vis(A.refl(A.stack(*m.T2[(sp, p)]), A.TYPES[t]))), flush=True)
print('板間ケラチン無し（範囲外）  ', metric(noker), flush=True)
