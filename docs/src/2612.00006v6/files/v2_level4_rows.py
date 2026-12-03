"""§19 チェックリスト 2: 段 4 の a（11, 13, 17, 19, 23, 29）の行の値の変化の下限（区間演算）。
変化 = Σ_{k∈{a,2a}, k≤30} (a/k) Σ_q (w_k(q) − ref_k(q))·S_{k,q}、S_{k,q} = Σ_{y<p≤Cy} 1/p、y = 2n/(k(q+1))、C = (q+1)/q。
d > 0 の項には S の下側 log C/log y − (log C)²/(2 log²y) − 2ε、d < 0 の項には上側 log C/log y + 2ε（Axler 命題 5.1）。
log y ∈ [L − log 615, L]。使い方: python v2_level4_rows.py L [表.json]  # no-test: 確認用"""
import sys, json
from fractions import Fraction as Fr
import numpy as np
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
lo_y = L - iv.log(iv.mpf(YC)); hi_y = L
eps = 1 / (20 * lo_y ** 3) + iv.mpf(3) / (16 * lo_y ** 4)
for a in [11, 13, 17, 19, 23, 29]:
    ch = iv.mpf(0)
    for k in range(a, 31, a):
        for q in range(2, QT + 1):
            ref = Fr(M[beta(k)][q], DW) - (Fr(31, 2048) if (k == 1 and q <= 7) else 0)
            d = Fr(w[f"{k},{q}"], G) - ref
            if d == 0: continue
            di = iv.mpf(d.numerator) / d.denominator
            lc = iv.log(iv.mpf(q + 1) / q)
            if d > 0: S = lc / hi_y - lc ** 2 / (2 * lo_y ** 2) - 2 * eps
            else: S = lc / lo_y + 2 * eps
            ch += iv.mpf(a) / k * di * S
    print(f'a = {a}: 行の値の変化 ≥ {float(ch.a):+.3e}（×L = {float((ch * L).a):+.5f}）')
