"""Theorem 1', item 1, the range L >= L0 (interval arithmetic; the paper uses L0 = 1e6).
For N >= 290, Z_N = exp(0.377 - 0.013N) (h = 1/100, B*_N = 1.17*290 + 1.3(N - 290)); N >= log((L/3 - 1)/r1)/h
by maximality of N, and the first Fan level j has j - 1 > log(B/r1)/h, B = L/(16 log L). Every Fan level has
r_l > B, so r_l - 2exp(-r_l) > B - 1 and rho_l <= rho~(B - 1); hence
  X(L) L <= eps0 [e^0.377 ((L/3 - 1)/r1)^-1.3 L + rho~(B - 1) e^0.377 (B/r1)^-1.3 L].
Both terms decrease in L for log L > 13/3, so the value at L0
bounds X(L) L for all L >= L0.
Options as in v2_n0_rigorous_fan.py: --exact (Fan's factor t^(-3/4)), --win=w. Version 5: python v2_n0_tail.py 1e6 --exact --win=0.015 -> 1.398e-03.
Usage: python v2_n0_tail.py L0 [--exact] [--win=w]   # no-test: verification script
"""
import sys
from mpmath import iv
iv.dps = 40
EXACT = '--exact' in sys.argv; WIN = iv.mpf(next((a[6:] for a in sys.argv if a.startswith('--win=')), '0.02'))   # 次の版: Fan の誤差を t^{-3/4}、窓 w
BFAC = int(next((a[7:] for a in sys.argv if a.startswith('--bfac=')), 16))   # B(L) = L/(BFAC log L)（v7 は 5）
sys.argv = [a for a in sys.argv if a != '--exact' and not a.startswith('--win=') and not a.startswith('--bfac=')]
L = iv.mpf(sys.argv[1]); eps0 = iv.mpf('1.0890e-4'); R1 = iv.log(iv.mpf(5) * 10**8)
EG = iv.exp(iv.mpf('0.57721566490153286060651209')); m0 = iv.mpf('0.5608228'); dw = iv.mpf('0.5649') - m0   # 窓 [u − 0.02, u] ⊂ [2.979, ∞) での ω の最大 ω(2.979) = 0.56482…（e^{−0.02·2500} の項は別に足す）
B = L / (BFAC * iv.log(L))
Ly = B - 1                                    # 最初の Fan の段は r_j > B だが P_j − 1 > e^{B} − 1 なので log(P_j − 1) > B − 1（agy 12-03 の指摘）
E = iv.mpf('4.403611') * Ly ** (iv.mpf('-0.75') if EXACT else iv.mpf('0.75')) * iv.exp(-iv.sqrt(Ly / iv.mpf('6.315')))
D = (1 - 1 / (20 * Ly ** 3) - iv.mpf(3) / (16 * Ly ** 4)) / (EG * Ly)
rmax = 1 - EG * (m0 - dw / iv.log(iv.mpf(4))) + (2 + iv.log(iv.mpf(4))) * E / (D * iv.log(iv.mpf(4))) + 2 * EG * iv.exp(-Ly * WIN)
t1 = iv.exp(iv.mpf('0.377')) * ((L / 3 - 1) / R1) ** iv.mpf('-1.3') * L
t2 = rmax * iv.exp(iv.mpf('0.377')) * (B / R1) ** iv.mpf('-1.3') * L
tot = eps0 * (t1 + t2)
print(f'L₀ = {sys.argv[1]}: r_max ≤ {float(rmax.b):.6f}、超過·L ≤ {float(tot.b):.3e}（c₁ = 0.012）')
