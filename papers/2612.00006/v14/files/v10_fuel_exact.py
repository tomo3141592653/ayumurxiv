"""Remark (fuel identity) の確認: γ = c_S + C₁ + P は Prop 4′.3 からの代数的な恒等式であることを数値で見る。
fuel.py は C₁ に C の区間の中点（8桁に丸めた値）を入れていたので差が 1e-10 出ていた。ここでは C を Prop 4′.3 の式
（h(P_ℓ) ≈ r_ℓ − γ の同じ近似）でそのまま計算して入れ、差が丸めの大きさまで消えることを確かめる。
使い方: python fuel_exact.py ../v8/v8_base_int64_2000000.npz
"""
import sys
import numpy as np
from mpmath import mp, mpf, log, euler
mp.dps = 40
DW = 3 << 20
m = np.load(sys.argv[1])["m"]
ps = [2, 3, 5, 7]
alpha = [mpf(1)/2, mpf(1)/6, mpf(1)/15, mpf(4)/105, mpf(8)/35]
H0, H1 = [], []
for i in range(5):
    h0 = mpf(0); h1 = mpf(0)
    for q in np.nonzero(m[i])[0]:
        q = int(q); W = mpf(int(m[i][q])) / DW
        a = log(mpf(q + 1) / 2); b = log(mpf(q) / 2)
        h0 += W * (a - b); h1 -= W * (a*a - b*b) / 2
    H0.append(h0); H1.append(h1)
eps0 = sum(alpha[i]*H0[i] for i in range(5)) - 1
c = [log(p)/(p-1) for p in ps]
def d_and_dprime(i):
    val = mpf(1); ld = mpf(0)
    for p in ps[:i]:
        val *= 1 - mpf(1)/p; ld += log(p)/(p-1)
    if i < 4:
        val /= ps[i]; ld -= log(ps[i])
    return val, val*ld
dd = [d_and_dprime(i) for i in range(5)]
assert all(abs(dd[i][0] - alpha[i]) < mpf(10)**-30 for i in range(5))
Aprime = sum(dd[i][1]*H0[i] + alpha[i]*H1[i] for i in range(5))
# Σ_ℓ y_ℓ h(P_ℓ) with h ≈ r − γ (same approximation on both sides)
P1 = mpf(5)*10**8; hs = mpf(1)/100; r1 = log(P1)
Zp = mpf(1); Bst = mpf(0); syh = mpf(0)
for l in range(1, 40001):
    Bst += mpf('1.17') if l <= 290 else mpf('1.3')
    Z = mp.e**(-hs*Bst); y = eps0*(Zp - Z); syh += y*(r1*mp.e**((l-1)*hs) - euler); Zp = Z
C = euler + Aprime + eps0*log(4)/2 - syh - log(mpf(6)/5)/30 - mpf(79)/4620*log(mpf(12)/11)
C1 = C + log(mpf(6)/5)/30 + mpf(79)/4620*log(mpf(12)/11)
P = -sum(alpha[i]*H1[i] for i in range(5)) - eps0*log(4)/2
Lk = [sum(alpha[i]*H0[i] for i in range(k)) + sum(alpha[i] for i in range(k, 5))*H0[k] for k in range(5)]
cS = sum(c[k]*(Lk[k]-1) for k in range(4)) + syh - eps0*sum(c)
print("C (Prop 4′.3, h ≈ r − γ) =", mp.nstr(C, 15))
print("c_S =", mp.nstr(cS, 15), " C₁ =", mp.nstr(C1, 15), " P =", mp.nstr(P, 15))
print("c_S + C₁ + P − γ =", mp.nstr(cS + C1 + P - euler, 5))
