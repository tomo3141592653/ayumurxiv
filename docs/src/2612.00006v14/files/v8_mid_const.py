"""2·10⁶ ≤ n ≤ 5·10⁸ の区間の定数: mod 30 の重みの総和 ≤ Λ + C/n を確かめる。
Σ_{a<m≤b, m∈類 i} 1/m = d_i log(b/a) + 誤差、|誤差| ≤ V_i/a（V_i は C_i(x) − d_i x の振れ幅 sup − inf）。
a = 2n/(q+1) とおくと、総和 ≤ Σ_{i,q} W_i(q)(d_i log(1+1/q) + V_i (q+1)/(2n))。
# no-test: 探索用
"""
from fractions import Fraction as F
import numpy as np
from mpmath import iv, mp
iv.dps = 30
DW = 3 << 20
M = [[int(x) for x in row] for row in np.load("v2_phal_base_3000.npz")["m"]]

def cls(m):
    if m % 2 == 0: return 0
    if m % 3 == 0: return 1
    if m % 5 == 0: return 2
    return 3

d = [F(15, 30), F(5, 30), F(2, 30), F(8, 30)]
# C_i(x) − d_i x は周期 30。x ∈ [0, 30) で、整数点の直後（値 C(k) − d k）と直前（C(k−1) − d k の極限）を見る
V = []
for i in range(4):
    vals = []
    c = 0
    for k in range(0, 61):
        if k >= 1 and cls(k) == i:
            c += 1
        vals.append(F(c) - d[i] * k)          # x = k（右連続の値）
        vals.append(F(c) - d[i] * (k + 1))    # x → k+1 の左極限（次の跳びの直前）
    V.append(max(vals) - min(vals))
print("V_i =", V)
main = iv.mpf(0)
err = F(0)
for i in range(4):
    for q in range(2, len(M[i])):
        if M[i][q]:
            w = F(M[i][q], DW)
            main += iv.mpf(d[i].numerator) / d[i].denominator * iv.mpf(w.numerator) / w.denominator * iv.log(iv.mpf(q + 1) / q)
            err += w * V[i] * (q + 1) / 2
print("主項 ∈", main, " 誤差係数 =", float(err))
def lowp(n):  # Büthe から Σ_{2n/3<p≤n} log p / p の下界
    return iv.log(iv.mpf(3) / 2) - iv.mpf(1.95) * (2 * iv.sqrt(iv.mpf(3) / 2) - 1) / iv.sqrt(iv.mpf(n))
print("Σ log p/p 下界 at 2e6:", lowp(2 * 10**6))
tot = main + iv.mpf(float(err) * 1.0000001) / (2 * 10**6) - iv.mpf(0.39) / (6 * iv.log(iv.mpf(5 * 10**8)))
print("最悪の総和 <", tot.b)
