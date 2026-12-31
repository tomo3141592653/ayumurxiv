"""ブロック節約の和 Σ_{10≤t≤T} G_t log(1+1/t) の下界。G_t = max(0, 旧総量の下界 − b(⌊t/2⌋))。
旧総量 = W_4(t) + A_4(t) ≥ (S_U m_4(t) + run_4(t))/(S_U D_W)（run は ⌊⌋ の和なので下界）。
b(k) = 1（k ≠ 5, 11）、31/30（k = 5）、4699/4620（k = 11）— 第2節の主張（k ≤ 10⁶ で確かめるのは別の道具）。
log(1+1/t) ≥ 2(x + x³/3 + x⁵/5)、x = 1/(2t+1)。各項を 2⁻⁶⁰ に切り捨てて足す。
使い方: python v8_block_sum.py base.npz T1 T2 ...
# no-test: 探索用
"""
import sys
from fractions import Fraction as F
import numpy as np
DW = 3 << 20
SU = 1 << 28
z = np.load(sys.argv[1])
m4 = z["m"][4]; r4 = z["run"][4]
Ts = sorted(int(x) for x in sys.argv[2:])
assert Ts[-1] < len(m4)
S = 2 ** 60
b = {5: F(31, 30), 11: F(4699, 4620)}
tot = 0
out = {}
neg = 0
for t in range(10, Ts[-1] + 1):
    k = t // 2
    old = F(SU * int(m4[t]) + int(r4[t]), SU * DW)
    G = old - b.get(k, 1)
    if G <= 0:
        neg += G < 0
    else:
        y = 2 * t + 1
        Lt = F(2 * (15 * y**4 + 5 * y**2 + 3), 15 * y**5)
        v = G * Lt * S
        tot += v.numerator // v.denominator
    if t in Ts:
        out[t] = tot
        print(f"T = {t}: 和 ≥ 0.{tot * 10**13 // S:013d}（切り捨て。分子 {tot} / 2^60）, G<0 の t の数 {neg}", flush=True)
c = F(out[Ts[-1]], S) + (F(31, 2048) - F(14851, 10**6)) * 0  # 補題 III は別に足す
import mpmath
mpmath.mp.dps = 30
print("補題 III を足す:", mpmath.mpf(out[Ts[-1]]) / S + (mpmath.mpf(31) / 2048 - mpmath.mpf('0.014851')) * mpmath.log(4))
