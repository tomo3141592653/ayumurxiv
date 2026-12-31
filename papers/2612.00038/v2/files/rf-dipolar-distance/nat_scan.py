"""替えない対 FAD3·Trp3（864）・窓 = 端+12〜+22: 距離、向き（PT と exact）、磁場の向き、速い交換、J。値は exact の S と、S/内側の平均（同じ対の 20 MHz〜端−10 を 10 MHz あたり）。
使い方: nat_scan.py <r|ori|B|fc>; # no-test"""
import sys
from core import *; import pt2
R = rotation_CtoD()[0][1]; A = nuclei('fad', 3, False); TC, TD = nuclei('trp', 3, False), nuclei('trp', 3, False, rot=R); B0 = field(); rng = np.random.default_rng(5)
def go(T, D, B=B0):
    e = max(span(A, B), span(T, B)); fq, it, N = spectrum(A, T, D, B); return band(fq, it, N, e + 12, e + 22), band(fq, it, N, e + 12, e + 22) / (band(fq, it, N, 20, e - 10) / (e - 30) * 10)
nC, nD = (np.linalg.eigh(d)[1][:, 0] for d in (DC, DD)); p = sys.argv[1]
if p == 'r':
    for r in (1.5, 1.6, 1.76, 1.9, 2.0, 2.125, 2.3, 2.5, 3.0): print('r', r, *('%.4e' % x for T, n in ((TC, nC), (TD, nD)) for x in go(T, point_dipole(r, n))), flush=True)
if p == 'ori':
    e = 0
    for nm, T, r in (('C', TC, 1.7594), ('D', TD, 2.1251)):
        e = max(span(A, B0), span(T, B0)); q, _ = pt2.Q(A, T, B0, e + 12, e + 22); ns = rng.normal(size=(5000, 3)); v = np.array([pt2.strength(q, point_dipole(r, n)) for n in ns]); w = np.array([go(T, point_dipole(r, n))[0] for n in ns[:12]])
        print(nm, 'PT 平均 %.3e 5%% %.3e 95%% %.3e 最小 %.3e 最大 %.3e' % (v.mean(), *np.quantile(v, [.05, .95]), v.min(), v.max()), 'exact 12本/PT', np.round(w / v[:12], 2), flush=True)
if p == 'B':
    for nm, T, D in (('C', TC, DC), ('D', TD, DD)): print(nm, *('%.3e' % go(T, D, field(n))[0] for n in ((1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 1), (1, -1, 1), (1, 1, -1))), flush=True)
if p == 'fc':
    for f in (0, .1, .3, .5, 1): print('fC', f, *('%.3e' % go(T, f * DC + (1 - f) * DD)[0] for T in (TC, TD)), flush=True)
