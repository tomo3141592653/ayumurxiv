"""球面 |x|²=r² 上の平均 m(σ) = E exp(iσ(β−1/2))、β = |a|²/r² ~ Beta(c/2,c/2) の式と上からの押さえを確かめる。
式: m(σ) = Γ(ν+1)(4/σ)^ν J_ν(σ/2)、ν=(c−1)/2（クンマーの第2公式）。
押さえ: σ ≤ c−1 で |m(σ)| ≤ exp(−σ²/(8(c+1)))（J の無限積とレイリー和 Σ j_{ν,k}^{-2} = 1/(4(ν+1))）。
使い方: uv run python check_sphere_char.py
"""
import numpy as np
from scipy.special import jv, gammaln
rng = np.random.default_rng(1)
def m_formula(s, c):
    nu = (c - 1) / 2
    return np.exp(gammaln(nu + 1) + nu * np.log(4 / s)) * jv(nu, s / 2)
for c in [3, 6, 11]:
    b = rng.beta(c / 2, c / 2, 400000)
    for s in [0.7, 3.0, 9.0]:
        mc = np.mean(np.exp(1j * s * (b - 0.5)))
        print(f"c={c} σ={s}: モンテカルロ {mc.real:+.4f}{mc.imag:+.4f}i  式 {m_formula(s, c):+.4f}")
import mpmath as mp
def logm(s, c):                      # log|m| を多倍長で
    nu = mp.mpf(c - 1) / 2
    return float(mp.loggamma(nu + 1) + nu * mp.log(4 / mp.mpf(s)) + mp.log(abs(mp.besselj(nu, mp.mpf(s) / 2))))
worst = 0
for c in [10, 50, 200, 1000]:
    s = np.linspace(0.01, c - 1, 300)
    r = np.exp(np.array([logm(x, c) for x in s]) + s**2 / (8 * (c + 1)))
    worst = max(worst, r.max()); print(f"c={c}: max |m|/押さえ = {r.max():.6f}")
print("押さえが破れていない:", worst <= 1 + 1e-9)
