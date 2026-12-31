"""v9: 単一大素数ブロックの最良係数 C を、基礎重みのメリン変換の式で出す（codex 2026-12-22 の式の確かめ）。
C = γ + A'(0) + ε₀ log4/2 − Σ y_ℓ h(P_ℓ) − log(6/5)/30 − 79 log(12/11)/4620
A(z) = Σ_i d_i(z) H_i(z)、H_i(0) = Σ_q W_i(q) log(1+1/q)、H_i'(0) = −Σ_q W_i(q)(log²((q+1)/2) − log²(q/2))/2。
区間演算（mpmath.iv）。q > LIM の尾は別に C_W の予算で抑える（ここでは部分和だけ）。
あわせて直接の和 Σ_{t≤T}(W_4+A_4 − 1) log(1+1/t) と、基礎の鎖の漸近 ε₀ log((T+1)/2) + γ(1+ε₀) + A'(0) を比べる。
使い方: python v9_mellin.py base.npz
# no-test: 探索用
"""
import sys
from fractions import Fraction as F
import numpy as np
from mpmath import iv, mp, mpf
iv.dps = 40; mp.dps = 40
DW = 3 << 20; SU = 1 << 28
z = np.load(sys.argv[1]); m = z["m"]; run = z["run"]
LIM = m.shape[1] - 1
ps = [2, 3, 5, 7]
# d_i(0), d_i'(0): d_i = Π_{j<i}(1−p_j^{-s}) · p_i^{-s}（i<4）、d_4 = Π(1−p^{-s})、s = 1+z
def d_and_dp(i):
    val = iv.mpf(1); logder = iv.mpf(0)
    for p in ps[:i]:
        val *= 1 - iv.mpf(1) / p
        logder += iv.log(p) / (p - 1)          # d/dz log(1−p^{-1-z}) = log p/(p^{1+z}−1)
    if i < 4:
        val /= ps[i]; logder -= iv.log(ps[i])
    return val, val * logder
H0 = []; H1 = []; CW = F(0)
alpha = [F(1, 2), F(1, 6), F(1, 15), F(4, 105), F(8, 35)]
for i in range(5):
    h0 = iv.mpf(0); h1 = iv.mpf(0)
    nz = np.nonzero(m[i])[0]
    for q in nz:
        q = int(q); W = iv.mpf(int(m[i][q])) / DW
        a = iv.log(iv.mpf(q + 1) / 2); b = iv.log(iv.mpf(q) / 2)
        h0 += W * (a - b); h1 -= W * (a * a - b * b) / 2
        CW += alpha[i] * F(int(m[i][q]) * (q + 1), DW)
    H0.append(h0); H1.append(h1)
    print(f"段 {i}: 非零 {len(nz)} 個, 最後 {nz.max()}, H(0) = {h0}, H'(0) = {h1}", flush=True)
A0 = iv.mpf(0); A1 = iv.mpf(0)
for i in range(5):
    d, dp = d_and_dp(i)
    assert abs(mpf(d.mid) - mpf(alpha[i].numerator) / alpha[i].denominator) < mpf(10) ** -30
    A0 += d * H0[i]; A1 += dp * H0[i] + d * H1[i]
print("A(0) − 1 の部分和:", A0 - 1)
print("A'(0) の部分和:", A1)
print("C_W の部分和（厳密）:", CW, "=", float(CW))
CWph = F(16338509220445, 66060288)
print("codex の言う C_W:", float(CWph), " 差:", float(CWph - CW))
# 直接の和との比較
eps0 = mpf((A0 - 1).mid); A1m = mpf(A1.mid)
mp_g = mp.euler
tot = mpf(0)
checks = {10**4, 10**5, 10**6, LIM}
for t in range(2, LIM + 1):
    B = mpf(SU * int(m[4][t]) + int(run[4][t])) / (SU * DW)
    tot += (B - 1) * mp.log1p(mpf(1) / t)
    if t in checks:
        pred = eps0 * mp.log(mpf(t + 1) / 2) + mp_g * (1 + eps0) + A1m
        print(f"T = {t}: 直接 Σ(B−1)log(1+1/t) = {mp.nstr(tot, 15)}, 式 = {mp.nstr(pred, 15)}, 差 = {mp.nstr(tot - pred, 5)}", flush=True)
