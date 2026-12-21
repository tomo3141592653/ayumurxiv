"""Theorem 1', item 1: interval-arithmetic check that the excess X(L) of Lemma I is below c1/L.
L = log n. Level l has cutoff P_l = ceil(exp(r_l)), r_l = R1*exp((l-1)h). N(L) is the largest N with
r_N + exp(-r_N) <= L/3 (so P_N <= n^(1/3)). Levels with r_l <= B(L) = L/(16 log L) are Bonferroni levels
(their error c4*E_B is bounded separately, item 2); the others are Fan levels, where Lemma I' gives
delta_l U_{P_l}(n) >= y_l (1 - rho_l), rho_l = rho~(r_l - 2exp(-r_l)), with
  rho~(t) = 1 - e^g (m0 - (M0 - m0)/log 4) + (2 + log 4) E(t)/(D-(t) log 4) + 2 e^g exp(-t/50),
  m0 = 0.5608228, M0 = 0.5649, E(t) = 4.403611 t^(3/4) exp(-sqrt(t/6.315)) ([Fa24, Thm 1.1]),
  D-(t) = e^-g (1 - 1/(20t^3) - 3/(16t^4))/t ([Ax17, Prop 6.1]); Fan levels need t >= 2500.
X(L) = eps0 Z_N + sum over Fan levels of y_l rho_l, y_l = eps0 (Z_{l-1} - Z_l). X does not increase in L,
so on [L, sL] it suffices that X(L) s L < c1; the script checks this at the left end of each step.
Version 5 options: --exact uses Fan's actual factor t^(-3/4) instead of t^(3/4); --ymin=T sets the least t for Fan levels
(default 2500); --win=w sets the window [u - w, u] and the term 2 e^g exp(-w t) (default 0.02; needs 3 - log 4/T - w >= 2.979).
Usage: python v2_n0_rigorous_fan.py c1 L_lo L_hi [s] [--rh] [--exact] [--ymin=T] [--win=w] [--bfac=F]
  version 7 draft: python v2_n0_rigorous_fan.py 0.01128 1.4e4 1.1e6 1.0005 --exact --ymin=250 --win=0.015 --bfac=5
  (--rh: Fan's conditional error term, levels from t >= 60; exploratory only, not used in the paper.)
Paper runs: version 4: python v2_n0_rigorous_fan.py 0.012 5.2e5 2e6 1.0005  -> last failure at L = 5.2313e5.
            version 5: python v2_n0_rigorous_fan.py 0.012 4.7e4 1.1e6 1.0005 --exact --ymin=250 --win=0.015  -> last failure at L = 4.7901e4.
# no-test: verification script
"""
import sys
from mpmath import iv, mpf
iv.dps = 40
c1 = iv.mpf(sys.argv[1]); L_lo = float(sys.argv[2]); L_hi = float(sys.argv[3])
RH = '--rh' in sys.argv; EXACT = '--exact' in sys.argv   # --exact: Fan の誤差を本来の (log y)^{-3/4} で（論文 v4 は大きめの ^{3/4}）
sys.argv = [a for a in sys.argv if a not in ('--rh', '--exact')]
WIN = float(next((a[6:] for a in sys.argv if a.startswith('--win=')), 0.02)); sys.argv = [a for a in sys.argv if not a.startswith('--win=')]   # 窓 [u − WIN, u]（3 − log 4/YMIN − WIN ≥ 2.979 が要る）
BFAC = int(next((a[7:] for a in sys.argv if a.startswith('--bfac=')), 16)); sys.argv = [a for a in sys.argv if not a.startswith('--bfac=')]   # B(L) = L/(BFAC log L)（v6 は 16、v7 案は 5）
YMIN = int(next((a[7:] for a in sys.argv if a.startswith('--ymin=')), 60 if RH else 2500)); sys.argv = [a for a in sys.argv if not a.startswith('--ymin=')]            # Fan の段に使う L_y の下限（RH の下では条件つきの評価で、窓の外の e^{−L_y/50} も小さい範囲）
eps0 = iv.mpf('1.0890e-4'); h = iv.mpf(1) / 100; R1 = iv.log(iv.mpf(5) * 10**8)
EG = iv.exp(iv.mpf('0.57721566490153286060651209'))          # e^γ（区間）
m0 = iv.mpf('0.5608228'); dw = iv.mpf('0.5649') - m0   # 窓 [u − 0.02, u] ⊂ [2.979, ∞) での ω の最大 ω(2.979) = 0.56482…（e^{−0.02·2500} の項は別に足す）
def r(l): return R1 * iv.exp((l - 1) * h)
def Bst(N): return iv.mpf(117) / 100 * min(N, 290) + iv.mpf(13) / 10 * max(0, N - 290)
def Z(N): return iv.exp(-h * Bst(N)) if N > 0 else iv.mpf(1)
def r_fan(l):
    Ly = r(l) - 2 * iv.exp(-r(l))                 # P_ℓ ≥ e^{r_ℓ} なので log(P_ℓ − 1) ≥ r_ℓ − 2e^{−r_ℓ}（r_fan は L_y ≥ 2500 で L_y について減る）
    E = (iv.mpf('0.449774') * Ly / iv.exp(Ly / 2)) if RH else iv.mpf('4.403611') * Ly ** (iv.mpf('-0.75') if EXACT else iv.mpf('0.75')) * iv.exp(-iv.sqrt(Ly / iv.mpf('6.315')))   # RH: 0.449774·x·log y/√y（y = P − 1 ≥ e^{L_y}）
    D = (1 - 1 / (20 * Ly ** 3) - iv.mpf(3) / (16 * Ly ** 4)) / (EG * Ly)
    return 1 - EG * (m0 - dw / iv.log(iv.mpf(4))) + (2 + iv.log(iv.mpf(4))) * E / (D * iv.log(iv.mpf(4))) + 2 * EG * iv.exp(-Ly * WIN)   # 窓 [u − 0.02, u] の外（e^{−0.02 L_y}、ω ≤ 1）の分
# 段ごとの値を先に計算する（区間）。y_ℓ r_ℓ の累積和を、Fan の段の始まり j から N までの和として使う
LMAX = 3 * (L_hi + 10)
RS = [None]; ZS = [iv.mpf(1)]; YR = [iv.mpf(0)]
l = 1
while True:
    rl = r(l)
    if rl.a > LMAX: break
    RS.append(rl); ZS.append(Z(l))
    YR.append(YR[-1] + (eps0 * (ZS[l - 1] - ZS[l]) * r_fan(l) if rl.a >= YMIN else iv.mpf(0)))
    l += 1
LMAXIDX = l - 1
def excess(L):
    Liv = iv.mpf(L)
    N = 0
    while N + 1 <= LMAXIDX and (RS[N + 1] + iv.exp(-RS[N + 1])).b <= (Liv / 3).a: N += 1
    B = Liv / (BFAC * iv.log(Liv))
    j = 1                                         # 最初の Fan の段（r_j > B の最初の j）
    while j <= N and RS[j].b <= B.a: j += 1
    if j <= N and (RS[j] - 2 * iv.exp(-RS[j])).a < YMIN: return None   # log(P_j − 1) ≥ r_j − 2e^{−r_j}
    tot = eps0 * ZS[N] + (YR[N] - YR[j - 1] if j <= N else iv.mpf(0))
    return tot, N
L = L_lo; fails = []
step = float(sys.argv[4]) if len(sys.argv) > 4 else 1.0005
while L <= L_hi:
    res = excess(L)
    if res is None: fails.append(L)
    else:
        tot, N = res
        if not (tot * iv.mpf(L) * step).b < c1.a: fails.append(L)
    L *= step
print(f'c₁ = {sys.argv[1]}、L ∈ [{L_lo:.3e}, {L_hi:.3e}]（刻み ×{step}、各刻みの右端で判定）: 崩れた点 {len(fails)} 個' + (f'、最後 {fails[-1]:.4e}' if fails else ''))
