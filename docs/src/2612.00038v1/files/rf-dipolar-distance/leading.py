"""PT の先頭の項: 振幅 ≈ <a'b'|[V,R_p]|ab>/Ω。等方なら Σ_p は l(l+1)=6 倍で S ≈ 6 (D:D/9) Σ|S_A|²|S_B|²/(N Ω²)。交換 J は [J S_A·S_B, R]=0 で先頭に出ない。
使い方: leading.py; # no-test"""
from core import *; import pt2
R = rotation_CtoD()[0][1]; B = field(); eps = np.zeros((3, 3, 3))
for i, j, k in ((0, 1, 2), (1, 2, 0), (2, 0, 1)): eps[i, j, k] = 1; eps[j, i, k] = -1
for a, b in ((2, 2), (3, 3), (4, 3)):
    for nm, rot, D in (('C', None, DC), ('D', R, DD)):
        A, T = nuclei('fad', a), nuclei('trp', b, rot=rot); EA, SA = pt2.eig(A, B); EB, SB = pt2.eig(T, B); N = len(EA) * len(EB)
        full = pt2.strength(pt2.Q(A, T, B)[0], D); lead = iso = 0; den = []
        Dp = [1j * (np.einsum('ik,ij->kj', eps[p], D) + np.einsum('jk,ij->ik', eps[p], D)) for p in range(3)]   # [S_p, V] = i ε_pik ... の係数
        for b1 in range(len(EB)):
            for b0 in range(len(EB)):
                om = EA[:, None] - EA[None, :] + EB[b1] - EB[b0]; m = (om > 75) & (om <= 85)
                if not m.any(): continue
                X = SA[:, m]; Y = SB[:, b1, b0]
                for p in range(3): lead += (np.abs(np.einsum('kj,kn,j->n', Dp[p], X, Y))**2 / om[m]**2).sum() / N
                iso += 6 * np.sum(D * D) / 9 * ((np.abs(X)**2).sum(0) * (np.abs(Y)**2).sum() / om[m]**2).sum() / N
        print(f'FAD{a}·Trp{b} {nm}: PT {full:.4e} 先頭 {lead:.4e} ({lead/full:.3f}) 等方の先頭 {iso:.4e} ({iso/full:.3f})', flush=True)
A, T = nuclei('fad', 3), nuclei('trp', 3)
for J in (0, .05, .65, -.65, 2, 5): print('J', J, 'S(TrpC) %.4e' % band(*spectrum(A, T, DC - 2 * J * np.eye(3), B)), flush=True)
