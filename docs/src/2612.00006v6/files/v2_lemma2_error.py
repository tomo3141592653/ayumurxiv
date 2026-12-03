"""補題 II の素数の和の誤差を明示的に押さえる（区間演算、表は有理数）。
log n = L のとき、総和の変化 ≤ A/L + E₂。A = Σ_{k,q} (w − ref)·log((q+1)/q)/k（< 0）。
区間 (y, Cy] の 1/p の和（y = 2n/(k(q+1))、C = (q+1)/q、L − log 615 ≤ log y ≤ L − log 1.5）を Axler 命題 5.1 で挟む:
  上: log(1 + log C/log y) + 2ε(y) ≤ log C/log y + 2ε(y)
  下: log C/log y − (log C)²/(2 log² y) − 2ε(y)
w − ref > 0 の項には上、< 0 の項には下を使うと E₂ ≤ Bpos·(1/(L − log 615) − 1/L) + Csq/(2(L − log 615)²) + 2·Babs·ε(e^{L − log 615})。
使い方: python v2_lemma2_error.py L [表.json]（既定 v2_w_K30_Q40.json。log 615 は一般に log(15(Q+1))）
# no-test: 探索用
"""
import sys, json
import numpy as np
from fractions import Fraction as Fr
from mpmath import iv
iv.dps = 40
L = iv.mpf(sys.argv[1])
t = json.load(open(sys.argv[2] if len(sys.argv) > 2 else "v2_w_K30_Q40.json")); G = t["denominator"]; w = t["w_numerators"]
QT = int(t["Q"]); YC = 15 * (QT + 1)   # y = 2n/(k(q+1)) ≥ n/(15(Q+1))（Q = 40 で 615）
z = np.load("v2_phal_base_3000.npz"); M = [[int(x) for x in r] for r in z["m"]]; DW = 3 << 20
def beta(u):
    for i, p in enumerate([2, 3, 5, 7]):
        if u % p == 0: return i
    return 4
A = Bpos = Babs = Csq = iv.mpf(0)
for k in range(1, 31):
    for q in range(2, QT + 1):
        ref = Fr(M[beta(k)][q], DW) - (Fr(31, 2048) if (k == 1 and q <= 7) else 0)
        d = Fr(w[f"{k},{q}"], G) - ref
        di = iv.mpf(d.numerator) / d.denominator
        lc = iv.log(iv.mpf(q + 1) / q)
        A += di * lc / k
        if d > 0: Bpos += di * lc / k
        Babs += abs(di) / k
        Csq += abs(di) * lc * lc / k
ly = L - iv.log(iv.mpf(YC))
eps = 1 / (20 * ly ** 3) + iv.mpf(3) / (16 * ly ** 4)
E2 = Bpos * (1 / ly - 1 / L) + Csq / (2 * ly ** 2) + 2 * Babs * eps
print(f"A ∈ [{float(A.a):.12f}, {float(A.b):.12f}]、Bpos ≤ {float(Bpos.b):.6f}、Babs ≤ {float(Babs.b):.6f}、Csq ≤ {float(Csq.b):.6f}")
print(f"L = {sys.argv[1]}: E₂·L ≤ {float((E2 * L).b):.3e}、(A/L + E₂)·L ≤ {float((A + E2 * L).b):.12f}")
