"""Exact data of the 189-block certificate needed by Section 5‴.  # no-test: verification script
Prints (exact rationals, shown as floats rounded up):
  SG  = sum_t G_t,  SG2 = sum_t G_t / t^2,
  for each class of a (beta4(a) <= 3, beta4(a) = 4): K = max_a a*sum_t max(0, dl_{a,t})/t and K' = max_a a*sum_t max(0, dl_{a,t}),
  where dl_{a,t} = sum_{a|j<=k} (u_j(t) - y_j(t)).
Usage: python -I v17_n0_blocks.py <folder with v2_phal_base_3000.npz> v7_blocks189.json
"""
import sys, json
from fractions import Fraction as Fr
import numpy as np
here = sys.argv[1]; data = json.load(open(sys.argv[2]))
m = np.load(here + '/v2_phal_base_3000.npz')['m']; DW = 3 << 20; H = 1 << 45
def beta4(x):
    for i, q in enumerate((2, 3, 5, 7)):
        if x % q == 0: return i
    return 4
SG = Fr(0); SG2 = Fr(0); K = {}; Kp = {}
for key, y in data.items():
    t = int(key); k = t // 2
    if len(y) == k + 1: y = y[1:]
    u = [Fr(int(m[beta4(j) if j > 1 else 4][t // j]), DW * j) for j in range(1, k + 1)]
    G = sum(u) - Fr(sum(y), H); SG += G; SG2 += G / t**2
    for a in range(2, k + 1):
        dl = sum(u[j - 1] for j in range(a, k + 1, a)) - Fr(sum(y[a - 1::a]), H)
        if dl > 0: K[a] = K.get(a, 0) + a * dl / t; Kp[a] = Kp.get(a, 0) + a * dl
print('SG <=', float(SG) * (1 + 1e-12), ' SG2 <=', float(SG2) * (1 + 1e-12))
for name, sel in (('beta4<=3', lambda a: beta4(a) <= 3), ('beta4=4', lambda a: beta4(a) == 4)):
    aa = [a for a in K if sel(a)]
    a1 = max(aa, key=lambda a: K[a]); a2 = max(aa, key=lambda a: Kp[a])
    print(name, 'K <=', float(K[a1]) * (1 + 1e-12), 'at a =', a1, ' K\' <=', float(Kp[a2]) * (1 + 1e-12), 'at a =', a2)
for lev in range(5):
    aa = [a for a in K if beta4(a) == lev]
    if aa: a1 = max(aa, key=lambda a: K[a]); print(' level', lev, 'max K', float(K[a1]), 'at', a1)
