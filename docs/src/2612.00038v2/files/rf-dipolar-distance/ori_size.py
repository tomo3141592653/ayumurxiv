"""PT の Q から、距離を決めて向きだけ振ったときの強さの幅。使い方: ori_size.py <nat|lab> "F,T:Δ ..."; 出力に C_min/D_max（向きが分からなくても分かれるか）
# no-test"""
import sys
from core import *; import pt2
lab = sys.argv[1] == 'lab'; R = rotation_CtoD()[0][1]; ns = np.random.default_rng(5).normal(size=(5000, 3)); ns /= np.linalg.norm(ns, axis=1)[:, None]
P = lambda r: KAPPA / 2 / r**3 * (np.eye(3)[None] - 3 * np.einsum('ki,kj->kij', ns, ns)).reshape(-1, 9)
for s in sys.argv[2].split():
    ft, d = s.split(':'); a, b = map(int, ft.split(',')); d = float(d); o = {}
    for nm, rot, D, r in (('C', None, DC, 1.7594), ('D', R, DD, 2.1251)):
        A, T = nuclei('fad', a, lab), nuclei('trp', b, lab, rot=rot); e = max(span(A, field()), span(T, field())); q, i = pt2.Q(A, T, field(), e + d, e + d + 10)
        v = np.einsum('ki,ij,kj->k', P(r), q, P(r)); o[nm] = (v.min(), v.mean(), v.max(), pt2.strength(q, D))
    c, x = o['C'], o['D']; print(f'{sys.argv[1]} FAD{a}·Trp{b} N={i["dim"]} 端 {e:.1f} Δ={d:.0f}: C 最小/平均/最大 {c[0]:.2e} {c[1]:.2e} {c[2]:.2e} (max/min {c[2]/c[0]:.2f}) D {x[0]:.2e} {x[1]:.2e} {x[2]:.2e} ({x[2]/x[0]:.2f}) 結晶 C/D {c[3]/x[3]:.2f}  C最小/D最大 {c[0]/x[2]:.2f}', flush=True)
