"""主な補正を比の指標 (喉の模型÷実測)÷(頭頂の模型÷実測) で計算し直す。nm の差の表（unified_table.md・plan.md）と並べる。"""
import table2_model as m
from residual_map import EMP
from centroid_peak import both
import anatobird_style as A
def cen(L): return both(L)[1]
n_orig = m.n_mel
SP = ('branickii', 'hybrid', 'gularis')
def ratio(fn):
    out = []
    for sp in SP:
        q = {p: fn(sp, p)/EMP[(sp, p)] for p in ('gorget', 'crown')}
        out.append(q['gorget']/q['crown'])
    return ' / '.join(f'{x:.3f}' for x in out)
print('補正なし              ', ratio(lambda sp, p: cen(m.stack(*m.T2[(sp, p)]))), flush=True)
def comb(sp, p):
    air, cor, ker, lay, mel, ptt = m.T2[(sp, p)]
    m.n_mel = lambda l: 1.55 + 23700/l**2 - 1j*0.56*np.exp(-l/270)
    c = cen(m.stack(air, 0.001, ker, lay, mel, 2*mel+air, fa=1.0, fa_top=1.0)); m.n_mel = n_orig; return c
import numpy as np
print('伸び以外を併用         ', ratio(comb), flush=True)
for t in ('I', 'II', 'III'):
    print(f'体積分率の型{t:3s}（共通）', ratio(lambda sp, p: A.cen(A.refl(A.stack(*m.T2[(sp, p)]), A.TYPES[t]))[1]), flush=True)
