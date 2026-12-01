"""主な指標: 喉の(模型÷実測) ÷ 頭頂と尾の(模型÷実測)の幾何平均。補正ごとに計算する。1.024 以下なら反証。"""
import math, numpy as np
import table2_model as m
from residual_map import EMP
from centroid_peak import both
import anatobird_style as A
def cen(L): return both(L)[1]
n_orig = m.n_mel
SP = ('branickii', 'hybrid', 'gularis')
def metric(fn):
    out = []
    for sp in SP:
        q = {p: fn(sp, p)/EMP[(sp, p)] for p in ('gorget', 'crown', 'tail')}
        out.append(q['gorget']/math.sqrt(q['crown']*q['tail']))
    return ' / '.join(f'{x:.3f}' for x in out)
def comb(sp, p):
    air, cor, ker, lay, mel, ptt = m.T2[(sp, p)]
    m.n_mel = lambda l: 1.55 + 23700/l**2 - 1j*0.56*np.exp(-l/270)
    c = cen(m.stack(air, 0.001, ker, lay, mel, 2*mel+air, fa=1.0, fa_top=1.0)); m.n_mel = n_orig; return c
def noker(sp, p):
    air, cor, ker, lay, mel, ptt = m.T2[(sp, p)]
    return cen(m.stack(air, cor, 0.001, lay, mel, ptt))
print('補正なし               ', metric(lambda sp, p: cen(m.stack(*m.T2[(sp, p)]))), flush=True)
print('伸び以外を併用          ', metric(comb), flush=True)
for t in ('I', 'II', 'III'):
    print(f'体積分率の型{t:3s}（共通） ', metric(lambda sp, p: A.cen(A.refl(A.stack(*m.T2[(sp, p)]), A.TYPES[t]))[1]), flush=True)
print('板間ケラチン無し（範囲外）', metric(noker), flush=True)
