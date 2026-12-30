"""溶液（分子の向きがばらばら）の代わりに、磁場を分子の x,y,z に向けた3通りで垂直 RF の応答を平均する。D の向き（分子の中）を振ったときの幅。
重み n=0（強さ）と n=2（収率）、裾 k=1e6 込み、窓 端+12〜22 ÷ 内側（20〜端−10）。天然 FAD3·Trp3 exact。使い方: powder.py <C|D> <seed> <本数>; # no-test"""
import sys
from core import *
nm, seed, n = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); R = rotation_CtoD()[0][1]
A = nuclei('fad', 3, False); T = nuclei('trp', 3, False, rot=R if nm == 'D' else None); r = dict(C=1.7594, D=2.1251)[nm]
g = 1 / 2 / np.pi
def resp(D):
    win = np.zeros((3, 4)); ins = np.zeros((3, 2))
    for z in range(3):
        B = field(np.eye(3)[z]); e = max(span(A, B), span(T, B)); lo, hi = e + 12, e + 22
        H, SA, SB = pair(A, T, D, B); w, V = np.linalg.eigh(H.toarray()); N = len(w); iu = np.triu_indices(N, 1); f = w[iu[1]] - w[iu[0]]
        v2 = sum(np.abs(V.conj().T @ ((SA[k] + SB[k]) @ V))**2 for k in range(3) if k != z)[iu] / 2
        PS = 0.25 * sp.identity(N) - sum(SA[k] @ SB[k] for k in range(3)); p = np.real(np.einsum('ij,ij->j', V.conj(), PS @ V)); dp = p[iu[0]] - p[iu[1]]
        m = (f > lo) & (f <= hi); mid = (f > 20) & (f <= e - 10); L = (np.arctan((hi - f) / g) - np.arctan((lo - f) / g)) / np.pi; L[m] = 1
        for j, x in enumerate((v2, v2 * dp**2)): win[z, 2 * j], win[z, 2 * j + 1], ins[z, j] = x[m].sum() / N, (x * L).sum() / N, x[mid].sum() / N / (e - 30) * 10
    return win, ins
rng = np.random.default_rng(seed)
for n_ in rng.normal(size=(n, 3)):
    w, i = resp(point_dipole(r, n_)); a, b = w.mean(0), i.mean(0)
    print(nm, *('%.4e' % x for x in (a[0], a[0] / b[0], a[1] / b[0], a[2] / b[1], a[3] / b[1], w[2, 0] / i[2, 0], w[2, 2] / i[2, 1], w[2, 3] / i[2, 1])), flush=True)
