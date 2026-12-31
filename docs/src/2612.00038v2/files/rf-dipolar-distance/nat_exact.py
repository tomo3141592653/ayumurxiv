"""替えない対・替えた対の exact: 端の上の帯の強さ、式1、裾の床、基準帯との比。使い方: nat_exact.py <FAD> <Trp> <nat|lab>; # no-test"""
import sys
from core import *; import pt2
a, b, lab = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3] == 'lab'; R = rotation_CtoD()[0][1]; B = field(); res = {}
L = lambda f, i, g, lo, hi: (i * (np.arctan((hi - f) / g) - np.arctan((lo - f) / g)) / np.pi).sum()
for nm, rot, D in (('C', None, DC), ('D', R, DD)):
    A, T = nuclei('fad', a, lab), nuclei('trp', b, lab, rot=rot); e = max(span(A, B), span(T, B)); fq, it, N, e1 = spectrum(A, T, D, B, True); res[nm] = []
    for d in (0, 5, 10, 15, 20, 25, 30, 40):
        lo, hi = e + d, e + d + 10; s = band(fq, it, N, lo, hi)
        res[nm].append([s, band(fq, e1, N, lo, hi)] + [L(fq, it, k / 2 / np.pi / 1e6, lo, hi) / N for k in (1e6, 1e7)] + [pt2.strength(pt2.Q(A, T, B, lo + 1e-6, hi)[0], D)])
    print(nm, 'N', N, '幅 %.1f' % e, '帯の中の平均/10MHz %.3e 式1 %.3e' % (band(fq, it, N, 5, e) / (e - 5) * 10, band(fq, e1, N, 5, e) / (e - 5) * 10), '端より上の総和 %.3e' % band(fq, it, N, e, 999), flush=True)
print('Δ | C: S 式1 k=1e6 k=1e7 PT | D: 同 | 比 S 式1 1e6 1e7')
for d, c, x in zip((0, 5, 10, 15, 20, 25, 30, 40), res['C'], res['D']): print(d, '|', *('%.2e' % v for v in c), '|', *('%.2e' % v for v in x), '|', *('%.2f' % (c[i] / x[i]) if x[i] > 0 else 'nan' for i in range(4)))
