"""exact: 距離・向き・交換の速い平均・式1・部分標識。FAD3·Trp3（864）。
# no-test"""
import json, sys
from core import *; import pt2
R = rotation_CtoD()[0][1]; A = nuclei('fad', 3); TC, TD = nuclei('trp', 3), nuclei('trp', 3, rot=R); B = field(); part = sys.argv[1]
nC = np.linalg.eigh(DC)[1][:, 0]; nD = np.linalg.eigh(DD)[1][:, 0]
def go(A, T, D, B=B):
    fq, it, N, e1 = spectrum(A, T, D, B, True); return band(fq, it, N), band(fq, e1, N)
if part == 'r':
    for r in (1.5, 1.6, 1.7, 1.76, 1.8, 1.9, 2.0, 2.1, 2.125, 2.2, 2.3, 2.5, 3.0, 4.0):
        print('r', r, *(f'{x:.4e}' for T, n in ((TC, nC), (TD, nD)) for x in go(A, T, point_dipole(r, n))), flush=True)
if part == 'ori':
    rng = np.random.default_rng(3)
    for name, r, T in (('C', 1.7594, TC), ('D', 2.1251, TD)):
        v = np.array([go(A, T, point_dipole(r, n)) for n in rng.normal(size=(40, 3))])
        print(name, 'S 平均 %.4e 最小 %.4e 最大 %.4e sd %.2e | 式1 平均 %.3e 最小 %.3e 最大 %.3e' % (v[:, 0].mean(), v[:, 0].min(), v[:, 0].max(), v[:, 0].std(), v[:, 1].mean(), v[:, 1].min(), v[:, 1].max()), flush=True)
if part == 'B':
    rng = np.random.default_rng(4)
    for name, D, T in (('C', DC, TC), ('D', DD, TD)):
        v = np.array([go(A, T, D, field(n)) for n in rng.normal(size=(24, 3))])
        print(name, 'S 平均 %.4e 最小 %.4e 最大 %.4e | 式1 平均 %.3e 最小 %.3e 最大 %.3e' % (v[:, 0].mean(), v[:, 0].min(), v[:, 0].max(), v[:, 1].mean(), v[:, 1].min(), v[:, 1].max()), flush=True)
if part == 'fc':   # 速い交換: D も Trp の超微細も重み平均（Wong 2021 の composite。C と D の Trp の核は別なので、ここでは D だけ平均した近似）
    for f in (0, .1, .2, .3, .5, .7, 1): print('fC', f, *(f'{x:.4e}' for T in (TC, TD) for x in go(A, T, f * DC + (1 - f) * DD)), flush=True)
if part == 'lab':  # 一つの核だけ標識が抜けた分子
    for w, names in (('fad', order('fad')[:3]), ('trp', order('trp')[:3])):
        for n in names:
            o = []
            for rot, D in ((None, DC), (R, DD)):
                a = nuclei('fad', 3, unlabelled=(n,) if w == 'fad' else ()); t = nuclei('trp', 3, rot=rot, unlabelled=(n,) if w == 'trp' else ())
                o.append(go(a, t, D)[0])
            print(w, n, *(f'{x:.4e}' for x in o), flush=True)
