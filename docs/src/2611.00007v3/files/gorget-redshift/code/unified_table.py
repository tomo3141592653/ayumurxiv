"""査読3回目の次の一手: 「伸び以外を併用しても残る」と「一律の伸びで合う」を、同じ対象・同じ指標（主なローブの重心）・同じ実測（図4の画素読み EMP）で一枚の表にする。
行: (1) そのまま (2) 伸び以外を許容範囲の限界まで同時に（n(600)≈1.62、空気の割合 1.0、皮層なし、上の板を通常の板 2mel+air に）
    (3) 実測に合わせるのに要る一律の倍率（全層の厚さ×s、他はそのまま）(4) C. orina の δ（喉26°・頭頂14°）を借りた倍率 cosδ"""
import numpy as np, table2_model as m
from residual_map import EMP
from centroid_peak import both
n_orig = m.n_mel
def cen(L): return both(L)[1]
def S(v, s, **kw):
    air, cor, ker, lay, mel, ptt = v
    return m.stack(air*s, cor*s, ker*s, lay, mel*s, ptt*s, **kw)
def solve(v, target):
    lo, hi = 0.5, 1.2
    for _ in range(30):
        mid = (lo+hi)/2
        if cen(S(v, mid)) > target: hi = mid
        else: lo = mid
    return (lo+hi)/2
print('| 個体・部位 | 実測 | (1) そのまま | (2) 伸び以外を併用 | (3) 合わせる倍率 | (4) C. orina の δ を借りる |')
print('|---|---|---|---|---|---|')
for patch in ('gorget', 'crown'):
    for sp in ('branickii', 'hybrid', 'gularis'):
        v = m.T2[(sp, patch)]; e = EMP[(sp, patch)]
        m.n_mel = n_orig
        c1 = cen(m.stack(*v))
        s3 = solve(v, e)
        d = 26 if patch == 'gorget' else 14
        c4 = cen(S(v, np.cos(np.radians(d))))
        m.n_mel = lambda l: 1.55 + 23700/l**2 - 1j*0.56*np.exp(-l/270)
        air, cor, ker, lay, mel, ptt = v
        c2 = cen(m.stack(air, 0.001, ker, lay, mel, 2*mel+air, fa=1.0, fa_top=1.0))
        m.n_mel = n_orig
        print(f'| {sp} {patch} | {e} | {c1:.0f}（{c1-e:+.0f}） | {c2:.0f}（{c2-e:+.0f}） | ×{s3:.3f} | {c4:.0f}（{c4-e:+.0f}） |', flush=True)
