"""三つの重み n=0,1,2（|V|²·|ΔP_S|^n、V は磁場に垂直な2成分の平均、n=0 は S）で、窓の中の線（幅ゼロ）と、窓の外の線の裾（HWHM k/2π）を比べる。
n=2: 等しい反応速度・一重項始まり・一重項収率なら、弱い RF の二次の収率変化は Σ|V|²(ΔP)² × ローレンツ型（占有の差 × 収率の差、コヒーレンスは無視）。
使い方: yield_floor.py <FAD> <Trp> <nat|lab> <Δ>; # no-test"""
import sys
from core import *
a, b, lab, d = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3] == 'lab', float(sys.argv[4]); R = rotation_CtoD()[0][1]; B = field(); out = {}
for nm, rot, D in (('C', None, DC), ('D', R, DD)):
    A, T = nuclei('fad', a, lab), nuclei('trp', b, lab, rot=rot); e = max(span(A, B), span(T, B)); lo, hi = e + d, e + d + 10
    H, SA, SB = pair(A, T, D, B); w, V = np.linalg.eigh(H.toarray()); N = len(w); iu = np.triu_indices(N, 1); f = (w[iu[1]] - w[iu[0]])
    v2 = sum(np.abs(V.conj().T @ ((SA[k] + SB[k]) @ V))**2 for k in (0, 1))[iu] / 2
    PS = 0.25 * sp.identity(N) - sum(SA[k] @ SB[k] for k in range(3)); p = np.real(np.einsum('ij,ij->j', V.conj(), PS @ V)); dp = np.abs(p[iu[0]] - p[iu[1]])
    m = (f > lo) & (f <= hi); mid = (f > 20) & (f <= e - 10); r = []
    for n in (0, 1, 2):
        x = v2 * dp**n; g = lambda k: (x[~m] * (np.arctan((hi - f[~m]) / (k / 2e6 / np.pi)) - np.arctan((lo - f[~m]) / (k / 2e6 / np.pi))) / np.pi).sum() / N
        r.append([x[m].sum() / N] + [g(k) for k in (1e5, 1e6, 1e7)] + [x[mid].sum() / N / (e - 30) * 10])
    out[nm] = np.array(r)
print(' '.join(sys.argv[1:]), 'N', N, '窓 %.1f–%.1f' % (lo, hi))
for n in (0, 1, 2):
    for nm in 'CD': print(f' n={n} {nm}: 窓 {out[nm][n][0]:.2e} 裾 1e5/1e6/1e7 ' + ' '.join('%.2e' % z for z in out[nm][n][1:4]) + ' 内側の平均 %.2e' % out[nm][n][4] + ' 窓/内側 %.4f' % (out[nm][n][0] / out[nm][n][4]))
    c, x = out['C'][n], out['D'][n]; print(f'   比 C/D: 幅ゼロ {c[0]/x[0]:.2f}  ' + ' '.join('%.2f' % ((c[0] + c[i]) / (x[0] + x[i])) for i in (1, 2, 3)) + '  内側で割った比 ' + ' '.join('%.2f' % ((c[0] + c[i]) / c[4] / ((x[0] + x[i]) / x[4])) for i in (1, 2, 3)))
