"""ChatGPT ノート §4 の Σ_ℓ δ_ℓ < 0.014853 を、論文 v6 の定義どおりに全段足して確かめる（mpmath、50 桁）。
δ_ℓ = y_ℓ/(D(P_ℓ) log 4)、y_ℓ = ε₀(Z_{ℓ−1} − Z_ℓ)、Z_ℓ = e^{−h B*_ℓ}、B*_ℓ = Σ_{j≤ℓ} β_j（β=1.17 for ℓ≤290、1.3 after）、h=1/100、
r_ℓ = log(5·10^8) e^{(ℓ−1)h}、P_ℓ = ⌈e^{r_ℓ}⌉。Axler Prop 6.1: D(P) ≥ e^{−γ}(1 − 1/(20 log³x) − 3/(16 log⁴x))/log x、x = P − 1 ≥ 46,909,038。
log x ≤ r_ℓ と log x > 20 を使って上から押さえる。ε₀ < 1.0890e-4。
# no-test: 検算用
"""
from mpmath import mp, mpf, exp, log, euler
mp.dps = 50
h = mpf(1) / 100; eps0 = mpf('1.0890e-4'); r1 = log(mpf(5) * 10**8)
corr = 1 - 1 / (20 * mpf(20)**3) - 3 / (16 * mpf(20)**4)
S = mpf(0); B = mpf(0); Zprev = mpf(1)
for l in range(1, 20001):
    B += mpf('1.17') if l <= 290 else mpf('1.3')
    Z = exp(-h * B); r = r1 * exp((l - 1) * h)
    S += eps0 * (Zprev - Z) * exp(euler) * r / (log(4) * corr)
    Zprev = Z
print('sum of delta bound over 20000 levels:', mp.nstr(S, 12), ' remaining tail Z_20000*r term ~', mp.nstr(Zprev * r1 * exp(20000 * h), 5))
c4 = mpf(31) / 2048
print('c4 - sum =', mp.nstr(c4 - S, 10), ' extra coefficient (c4 - sum) log 4 =', mp.nstr((c4 - S) * log(4), 10))
