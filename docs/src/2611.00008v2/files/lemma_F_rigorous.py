"""補題 F と F' の上界を、有理数（Fraction）と上向きの切り上げだけで計算する。浮動小数は使わない。
実行: .venv/bin/python ayumu-lab/research/floor-sums/lemma_F_rigorous.py
出力: 各区間の上界と合計。定理で使う定数 π_1000、ζ(5) の有理数の上界も出す。

記号: F_S(b) = Σ_{0≤j<b}(h_S(j)−μ_S)、F'_S(b) = Σ_{1≤j≤b}(h_S(j)−μ_S)。
C_F  = Σ_{b≥2} sup_S F_S(b)^+ / b^2
C'_F = Σ_{b≥2} (−inf_{S: (S,b)=1} F'_S(b))^+ / b^2

区間ごとに足すもの:
 b<40:  F について、sup_S F_S(b) ≤ max_T [F_T(b) + μ_T·b·c'_b − h_T(0)·L(b·c'_b)]。
        T は素数 < b の部分集合、c'_b ≥ Σ_{p≥b} p^-2 の有理数の上界、L(x) = x − x²/2 ≤ 1 − e^{−x}。
        右辺は s = b·c'_b での値で、補題 F の証明の f(s) の最大値。
        F' について、inf ≥ min_T F'_T(b)。T は素数 < b のうち b を割らないものの部分集合。
 40≤b<20000: |F_T(b)|, |F'_T(b)| ≤ Π_{p<b}(1+1/p) − 1。F にはさらに b·c'_b を足す。
 b≥20000: Π_{p<b}(1+1/p) ≤ Π_{p<b}(1−1/p)^{-1} < e^γ log b (1 + 1/log² b)（Rosser–Schoenfeld 1962 の Theorem 8 の形を、補正因子を大きめに取って使う。b ≥ 286）。
        b·c'_b ≤ b/(b−1) ≤ 2。Σ_{b≥B}(A log b + C)/b² ≤ (A log(B−1) + A + C)/(B−1)。
"""
import itertools
from fractions import Fraction as Fr
from math import ceil
SCALE = 10**40
def up(x):  # 上向きに切り上げた有理数
    return Fr(ceil(x*SCALE), SCALE)
def primes(n):
    s = bytearray([1])*(n+1); s[0]=s[1]=0
    for i in range(2,int(n**.5)+1):
        if s[i]: s[i*i::i]=bytearray(len(s[i*i::i]))
    return [i for i in range(n+1) if s[i]]
PMAX = 10**6
PR = primes(PMAX)
# Σ_{p ≤ 10^6} p^-2 を上向きに切り上げて足し、Σ_{n>10^6} n^-2 ≤ 1/10^6 を足す → P(2) の上界
P2_up = Fr(0)
for p in PR: P2_up = up(P2_up + Fr(1, p*p))
P2_up += Fr(1, PMAX)
def cb_up(b):  # Σ_{p≥b} p^-2 ≤ P2_up − Σ_{p<b} p^-2（引く和は正確）
    return P2_up - sum(Fr(1,p*p) for p in PR if p < b)
def L(x): return x - x*x/2
def hT(T, j):
    r = Fr(1)
    for p in T:
        if j % p == 0: r *= Fr(p-1, p)
    return r
B0, B1 = 40, 20000
CF_small = Fr(0); CFp_small = Fr(0)
for b in range(2, B0):
    cb = cb_up(b)
    allT = [p for p in PR if p < b]
    best = None
    for r in range(len(allT)+1):
        for T in itertools.combinations(allT, r):
            muT = Fr(1)
            for p in T: muT *= 1 - Fr(1,p*p)
            h0 = hT(T, 0)
            F = h0 + sum(hT(T,j) for j in range(1,b)) - b*muT
            val = F + muT*b*cb - h0*L(b*cb)
            if best is None or val > best: best = val
    CF_small += max(best, 0) / (b*b)
    copT = [p for p in allT if b % p != 0]
    worst = None
    for r in range(len(copT)+1):
        for T in itertools.combinations(copT, r):
            muT = Fr(1)
            for p in T: muT *= 1 - Fr(1,p*p)
            Fp = sum(hT(T,j) for j in range(1,b+1)) - b*muT
            if worst is None or Fp < worst: worst = Fp
    CFp_small += max(-worst, 0) / (b*b)
print("b<40:        C_F part <=", float(up(CF_small)), "  C'_F part <=", float(up(CFp_small)))
prod = Fr(1); cum2 = Fr(0); i = 0
CF_mid = Fr(0); CFp_mid = Fr(0)
for b in range(2, B1):
    while PR[i] < b:
        prod = up(prod * Fr(PR[i]+1, PR[i])); cum2 += Fr(1, PR[i]**2); i += 1
    if b >= B0:
        cb = P2_up - cum2
        CF_mid = up(CF_mid + (prod - 1 + b*cb) / (b*b))
        CFp_mid = up(CFp_mid + (prod - 1) / (b*b))
print("40≤b<20000:  C_F part <=", float(CF_mid), "  C'_F part <=", float(CFp_mid))
# 尾: A = e^γ (1 + 1/(2 log² B1)) の上界、log(B1−1) の上界を有理数で
eg_up = Fr(17811, 10000)            # e^γ = 1.78107... < 1.7811
log_up = Fr(99035, 10000)           # log 19999 = 9.90343... < 9.9035
log_lo = Fr(99030, 10000)           # log 20000 > 9.9030（1/(2 log²) の上界用）
A = eg_up * (1 + 1/(log_lo*log_lo))   # RS の補正因子は 1+1/(2L²) でも 1/(1−1/(2L²)) でも 1+1/L² 以下
tail_F  = (A*log_up + A + 2) / (B1-1)
tail_Fp = (A*log_up + A) / (B1-1)
print("b≥20000:     C_F part <=", float(tail_F), "  C'_F part <=", float(tail_Fp))
CF = CF_small + CF_mid + tail_F; CFp = CFp_small + CFp_mid + tail_Fp
print("C_F  <=", float(up(CF)))
print("C'_F <=", float(up(CFp)))
# 定理で使う定数
pz = Fr(1)
for p in PR:
    if p > 1000: break
    pz *= Fr(p, p+1)
z5_up = sum(Fr(1, n**5) for n in range(1, 11)) + Fr(1, 4*10**4)   # ζ(5) ≤ Σ_{n≤10} n^-5 + ∫_10^∞ x^-5 dx
mu1000_lo = Fr(1)
for p in PR:
    if p > 1000: break
    mu1000_lo *= 1 - Fr(1, p*p)
pi2_lo, pi2_hi = Fr(98696,10000), Fr(98697,10000)   # π² の上下
six_over_pi2_lo = 6/pi2_hi
print("π_1000 = Π_{p≤1000} p/(p+1) <=", float(up(pz)), "   ζ(5) <=", float(z5_up))
brF = six_over_pi2_lo*(1-pz)/z5_up - CF
# 逆向き: (6/π²)(1/μ_S − 1)、μ_S = Π_{p≤1000}(1−p^-2) なので 1/μ_S ≥ 1/Π
brFp = six_over_pi2_lo*(1/mu1000_lo - 1)/z5_up - CFp
print("負の側の括弧 (6/π²)(1−π_z)/ζ(5) − C_F  >=", float(brF))
print("正の側の括弧 (6/π²)(1/μ_z − 1)/ζ(5) − C'_F >=", float(brFp))
