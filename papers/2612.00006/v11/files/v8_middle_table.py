"""100 ≤ L = log n ≤ 14000 の誤差表（codex のレビュー 2026-12-22 の第1節）を区間演算で確かめる。
# no-test: 探索用
"""
from mpmath import iv
iv.dps = 30
eps0 = iv.mpf('1.0890e-4')
r1 = iv.log(iv.mpf(5) * 10**8)
h = iv.log(iv.mpf(4))
g = iv.euler
m0 = iv.mpf('0.5608228')
def e(s): return 1 / (20 * s**3) + 3 / (16 * s**4)
# (3) の定数: s ≥ 20 での 1 − m0 e^γ/(1+0.07/s³) と L/s³ の係数 e^γ·2e(s)s³ e^{2e(s)}/(h(1 − e(s)))
s = iv.mpf(20)
c0 = 1 - m0 * iv.exp(g) / (1 + iv.mpf('0.07') / s**3)
c1 = 2 * e(s) * s**3 * iv.exp(2 * e(s)) * iv.exp(g) / (h * (1 - e(s)))
print("(3) 定数項の損失 <", c0.b, "  L/s³ の係数 <", c1.b)
def row1(L): return L * eps0 * (r1 / (L / 3 - 1)) ** iv.mpf('1.17')
def row2(L): return eps0 * (iv.mpf('0.0013') * L + iv.mpf('0.16') * 33**2 / 20)
fact30 = iv.mpf(1)
for k in range(2, 31): fact30 *= k
row3 = iv.mpf('0.016') * 14000 * (h * iv.mpf('7.1')**30 / fact30 + 4 * iv.exp(-50))
row4 = 105 * 247328 * iv.mpf(100) * iv.exp(-100)
for lo, hi in [(100, 1000), (1000, 14000)]:
    tot = row1(iv.mpf(lo)) + row2(iv.mpf(hi)) + row3 + row4
    print(f"[{lo},{hi}]: 行1 {row1(iv.mpf(lo)).b}  行2 {row2(iv.mpf(hi)).b}  行3 {row3.b}  合計 < {tot.b}")
# 節約: L Σ_{n/6<p≤n/5} 1/p ≥ L log((L−log5)/(L−log6)) − L·(e(log(n/5)) + e(log(n/6)))
for L in [100, 1000, 14000]:
    L = iv.mpf(L)
    sv = L * iv.log((L - iv.log(5)) / (L - iv.log(6))) - L * (e(L - iv.log(5)) + e(L - iv.log(6)))
    loss5 = (iv.log((L - iv.log(5)) / (L - iv.log(6))) + e(L - iv.log(5)) + e(L - iv.log(6))) / 4
    print(f"L={L.a}: L·Σ1/p > {sv.a}, 節約·L > {(sv/20).a}, a=5 の損失 < {loss5.b}")
