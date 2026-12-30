"""点検の重大な指摘を独立に確かめる: 垂直 RF（B∥z なので p=x,y）の向きの幅、J=−2。# no-test"""
from core import *; import pt2
R = rotation_CtoD()[0][1]; B = field(); ns = np.random.default_rng(5).normal(size=(3000, 3)); ns /= np.linalg.norm(ns, axis=1)[:, None]
P = lambda r: KAPPA / 2 / r**3 * (np.eye(3)[None] - 3 * np.einsum('ki,kj->kij', ns, ns))
for a, b in ((3, 3), (4, 3)):
    A = nuclei('fad', a, False); o = {}
    for nm, rot, D, r in (('C', None, DC, 1.7594), ('D', R, DD, 2.1251)):
        T = nuclei('trp', b, False, rot=rot); EA, SA = pt2.eig(A, B); EB, SB = pt2.eig(T, B); e = max(np.ptp(EA), np.ptp(EB)); q3 = np.zeros((9, 9)); q2 = np.zeros((9, 9))
        for b1 in range(len(EB)):
            for b0 in range(len(EB)):
                om = EA[:, None] - EA[None, :] + EB[b1] - EB[b0]; f, i = np.where((om > e + 12) & (om <= e + 22))
                if not len(f): continue
                F = pt2.Fmat(EA, SA, f, i, np.full(len(f), EB[b1] - EB[b0])); G = pt2.Fmat(EB, SB, np.full(len(f), b1), np.full(len(f), b0), EA[f] - EA[i])
                am = np.einsum('kpi,j->kpij', F, SB[:, b1, b0]) + np.einsum('ik,kpj->kpij', SA[:, f, i], G)
                for q, ps, w in ((q3, slice(0, 3), 1), (q2, slice(0, 2), .5)): v = am[:, ps].reshape(-1, 9); q += w * (v.conj().T @ v).real
        d = P(r).reshape(-1, 9); o[nm] = [np.einsum('ki,ij,kj->k', d, q, d) for q in (q3, q2)] + [[pt2.strength(q, D) for q in (q3, q2)]]
    for k, l in enumerate(('3成分の和', '垂直2成分')): c, x = o['C'][k], o['D'][k]; print(a, b, l, '幅 C %.2f D %.2f  C最小/D最大 %.2f 結晶 C/D %.2f' % (c.max() / c.min(), x.max() / x.min(), c.min() / x.max(), o['C'][2][k] / o['D'][2][k]), flush=True)
A, T = nuclei('fad', 3), nuclei('trp', 3); s0 = band(*spectrum(A, T, DC, B))
for J in (-2, 2): print('J', J, '%.3f' % (band(*spectrum(A, T, DC - 2 * J * np.eye(3), B)) / s0))
