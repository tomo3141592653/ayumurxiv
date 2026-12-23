"""v9: C = γ + A'(0) + ε₀ log4/2 − Σ y_ℓ h(P_ℓ) − log(6/5)/30 − 79 log(12/11)/4620 の区間。
A(0)−1 = ε₀ と A'(0) は v9_mellin.py の部分和（q ≤ 2·10⁶）に、C_W ≤ 247,328 [Ph26] の残り予算 0.753 からの尾を足す。
h(P_ℓ) = r_ℓ − γ + θ·err_ℓ、err_ℓ = 3/(40 s²) + 1/(4 s³) + (s+1)/(e^s − 1) + 2e^{−r_ℓ}、s = log(e^{r_ℓ} − 1)。
# no-test: 探索用
"""
from mpmath import iv, mp, mpf
iv.dps = 40; mp.dps = 40
eps_part = iv.mpf(['0.000108893450058169925667702246866936060', '0.000108893450058169925667702246866936365'])
A1_part = iv.mpf(['-0.533417515365087882205393745195735373136', '-0.533417515365087882205393745195735372210'])
LIM = 2 * 10**6
budget = iv.mpf(247328) - iv.mpf(16338509220445) / 66060288      # Σ_{q>LIM} α₄ (q+1) W₄(q) ≤ budget
print("残り予算:", budget)
a4 = iv.mpf(8) / 35
# 尾: α₄ W log(1+1/q) ≤ α₄ W (q+1)/(q(q+1)) ≤ budget/(LIM(LIM+1))
tail0 = mp.mpf((budget / (iv.mpf(LIM) * (LIM + 1))).b)
# A'(0) の尾: d₄' H₄(0) の分は [0, ld·tail0]、d₄ H₄'(0) の分は [−tail0·(log((LIM+1)/2)+1/(2LIM)) , 0]（log(q/2)/q² は減少）
ld = sum(mp.log(p) / (p - 1) for p in (2, 3, 5, 7))
tail1_lo = -tail0 * (mp.log(mpf(LIM + 1) / 2) + 1)
tail1_hi = ld * tail0
print("尾: A(0) ≤", mp.nstr(tail0, 5), " A'(0) ∈ [", mp.nstr(tail1_lo, 5), ",", mp.nstr(tail1_hi, 5), "]")
eps0 = eps_part + iv.mpf([0, tail0])
A1 = A1_part + iv.mpf([tail1_lo, tail1_hi])
print("ε₀ ∈", eps0); print("A'(0) ∈", A1)
# Σ (y_ℓ/ε₀) r_ℓ と誤差の重み付き和
h = iv.mpf(1) / 100; r1 = iv.log(iv.mpf(5) * 10**8)
S = iv.mpf(0); Err = iv.mpf(0); Zprev = iv.mpf(1); Bs = iv.mpf(0); Ysum = iv.mpf(0)
NL = 20000
for l in range(1, NL + 1):
    Bs += iv.mpf('1.17') if l <= 290 else iv.mpf('1.3')
    Z = iv.exp(-h * Bs)
    r = r1 * iv.exp((l - 1) * h)
    w = Zprev - Z
    S += w * r; Ysum += w
    s = iv.log(iv.exp(r) - 1) if r.b < 200 else r - iv.mpf([0, '1e-80'])
    e = 3 / (40 * s**2) + 1 / (4 * s**3) + (s + 1) / (iv.exp(s) - 1) + 2 * iv.exp(-r)
    Err += w * e
    Zprev = Z
# ℓ > NL: w_ℓ r_ℓ は公比 e^{−0.003} の等比。尾 = (次の項)/(1 − e^{−0.003})
nxt = (Zprev - Zprev * iv.exp(-h * iv.mpf('1.3'))) * r1 * iv.exp(NL * h)
tailS = nxt / (1 - iv.exp(iv.mpf('-0.003')))
print("Σ(y/ε₀) r:", S, " 尾 ≤", mp.nstr(tailS.b, 5), " Σ(y/ε₀) =", Ysum, " Z_NL =", mp.nstr(Zprev.b, 5))
S = S + iv.mpf([0, tailS.b])
Err = Err + iv.mpf([0, Zprev.b * e.b])   # 残りの段の誤差は e_NL 以下、重みの和 Z_NL
print("重み付きの誤差 Σ(y/ε₀)·err ≤", mp.nstr(Err.b, 8), "（一律なら", mp.nstr((3 / (40 * mpf('20.03')**2)), 6), "台）")
g = iv.euler if hasattr(iv, 'euler') else iv.mpf([mp.euler - mpf(10)**-38, mp.euler + mpf(10)**-38])
center = g + A1 + eps0 * iv.log(4) / 2 - eps0 * (S - g) - iv.log(iv.mpf(6) / 5) / 30 - 79 * iv.log(iv.mpf(12) / 11) / 4620
C = center + eps0 * Err.b * iv.mpf([-1, 1])
print("中心（h = r − γ と置いた値）:", center)
print("C ∈", C)
print("一律 0.00023 なら C ∈", center + eps0 * iv.mpf('0.00023') * iv.mpf([-1, 1]))
