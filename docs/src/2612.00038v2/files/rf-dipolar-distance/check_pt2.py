"""1) pair_fast.py の値の再現 2) D→0 で exact/PT が 1 に近づくか 3) TrpC→TrpD の回転
# no-test"""
import time
from core import *; import pt2
for l, M in rotation_CtoD(): print('回転の残差', round(l, 4), M.round(4).tolist())
print('eig DC', np.linalg.eigvalsh(DC), 'DD', np.linalg.eigvalsh(DD), 'r', [(KAPPA / -np.linalg.eigvalsh(d)[0])**(1/3) for d in (DC, DD)])
print('order', order('fad')[:7], order('trp')[:7])
B = field()
for a, b in ((2, 2), (3, 3)):
    A, T = nuclei('fad', a), nuclei('trp', b); t = time.time(); q, info = pt2.Q(A, T, B); print(a, b, info, 'PT秒', round(time.time() - t, 1))
    for s in (0.03, 0.1, 0.25, 0.5, 0.59, 1, 1.5, 2):
        e = band(*spectrum(A, T, s * DC, B)); p = s * s * pt2.strength(q, DC); print(f'FAD{a}·Trp{b} D×{s}: exact {e:.4e} PT {p:.4e} 比 {e/p:.4f}', flush=True)
