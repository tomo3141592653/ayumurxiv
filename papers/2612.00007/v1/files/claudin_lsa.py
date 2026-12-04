"""Claudin, Durán & Andreotti 2017 (JFM 832 R2, arXiv:1710.10507) の溶解の線形安定性を解き直す。

式は arXiv の TeX ソースの (4.2)–(4.4), (4.26)–(4.32), 境界条件 (i)–(vi), 分散関係 (4.34) から写した。
無次元: η = kz, R = u*/(kν) = 1/x, x = kν/u*, η0 = kd = x R_d。
未知の6関数 Y = (U, W, St, Sn, Φ, F)（複素）。分散関係 σ + iω = q0 k F(0)。
戻り値 F0 = F(0)。 νσ/(q0 α) = x · Re F(0) / (α/u*)。

解き方: 3つの未知の初期値 (St(0), Sn(0), Φ(0)) について、壁から ηH まで
特解1本 + 斉次解3本を数値積分し、上端の3条件 W=St=F=0 の連立一次方程式で係数を決める（重ね合わせの射撃法）。
η は対数の変数 s = ln(η + ε) で積分する（壁ぎわの粘性底層が R に比例して薄いので）。
"""
import numpy as np
from scipy.integrate import solve_ivp, cumulative_trapezoid

KAPPA, R0T, RR, SS = 0.4, 25.0, 1 / 30, 1 / 3
A_H, B_H = 2000.0, 35.0
BETA_T = 0.7


class Base:
    """基本流 𝒰(η), 𝒫(η) を細かい対数格子で作って補間する。"""

    def __init__(self, R, eta0, beta_nu, etaH, n=6000):
        self.R, self.eta0, self.bnu = R, eta0, beta_nu
        eps = min(1e-3 / R, 1e-3) if R > 0 else 1e-6
        self.eps = eps
        e = np.concatenate([[0.0], np.geomspace(eps * 1e-3, etaH, n)])
        Ups = self.ups(e)
        # (-1+√(1+4Υ²R²))/(2Υ²R) を桁落ちしない形に: 2R/(1+√(1+4Υ²R²))
        Up = 2 * R / (1 + np.sqrt(1 + 4 * Ups**2 * R**2))
        U = cumulative_trapezoid(Up, e, initial=0.0)
        Pp = -1.0 / (Ups**2 * Up / BETA_T + 1.0 / (R * beta_nu))
        P = cumulative_trapezoid(Pp, e, initial=0.0)
        self.e, self.Up, self.U, self.Pp, self.P = e, Up, U, Pp, P

    def ups(self, e):
        R = self.R
        return KAPPA * (e + RR * self.eta0) * (1 - np.exp(-R * (e + SS * self.eta0) / R0T))

    def at(self, e):
        return (np.interp(e, self.e, self.U), np.interp(e, self.e, self.Up),
                np.interp(e, self.e, self.P), np.interp(e, self.e, self.Pp))


def rhs_factory(b):
    R, eta0, bnu = b.R, b.eta0, b.bnu

    def f(eta, Y):
        U, W, St, Sn, Ph, F = Y
        Ub, Up, P, Pp = b.at(eta)
        Ups = b.ups(eta)
        ex = np.exp(-R * (eta + SS * eta0) / R0T)
        Lc = (R / R0T) * (eta + SS * eta0) * (eta + RR * eta0)
        L = KAPPA * (-1 + ex * (1 - (R / R0T) * (eta + RR * eta0)
                               + Lc * (0.5 * St + B_H / (R + 1j * A_H) * (4 * U / Up + 1j * Sn))))
        den = 1.0 / R + 2 * Ups**2 * Up
        dU = -1j * W + (St - 2 * Ups * Up**2 * L) / den
        dW = -1j * U
        dSt = (1j * Ub + 4 / Up) * U + Up * W + 1j * Sn
        dSn = -1j * Ub * W + 1j * St
        Dif = Ups**2 * Up / BETA_T + 1.0 / (R * bnu)
        dPh = (F + W * P - Pp * (Ups**2 * St + 2 * Ups * L * Up * (1.0 / R + Ups**2 * Up)) / (BETA_T * den)) / Dif
        dF = 1j * P * U + (1j * Ub + Dif) * Ph
        return np.array([dU, dW, dSt, dSn, dPh, dF])
    return f


def solve(x, Rd=10.0, beta_nu=1e3, alpha_over_ustar=1e-6, etaH=10.0, rtol=1e-8):
    """x = kν/u*。戻り値 F(0)（複素）と νσ/(q0α)、および σν/(q0 u*) = x Re F0。"""
    R = 1.0 / x
    eta0 = x * Rd
    b = Base(R, eta0, beta_nu, etaH)
    f = rhs_factory(b)
    eps = b.eps

    # s = ln(η + eps) で積分: dY/ds = (η + eps) dY/dη
    def g(s, Y):
        eta = np.exp(s) - eps
        return (eta + eps) * f(max(eta, 0.0), Y)

    Up0 = b.Up[0]
    Pp0 = b.Pp[0]
    ratio = alpha_over_ustar
    # 初期値: U(0) = -𝒰'(0), W(0)=0, F(0) = ratio (𝒫'(0) + Φ(0))
    # 未知: St0, Sn0, Ph0
    base = np.array([-Up0, 0, 0, 0, 0, ratio * Pp0], complex)
    dirs = [np.array([0, 0, 1, 0, 0, 0], complex), np.array([0, 0, 0, 1, 0, 0], complex),
            np.array([0, 0, 0, 0, 1, ratio], complex)]
    span = (np.log(eps), np.log(etaH + eps))
    ends = []
    for y0 in [base] + dirs:
        sol = solve_ivp(lambda s, Y: g(s, Y) if True else None, span, y0, method="DOP853",
                        rtol=rtol, atol=1e-12)
        if not sol.success:
            raise RuntimeError(f"積分に失敗: x={x} {sol.message}")
        ends.append(sol.y[:, -1])
    yp, h1, h2, h3 = ends
    # 上端: W, St, F = 0 （添字 1, 2, 5）
    idx = [1, 2, 5]
    M = np.array([[h1[i], h2[i], h3[i]] for i in idx])
    rhs = -np.array([yp[i] for i in idx])
    c = np.linalg.solve(M, rhs)
    F0 = base[5] + c[2] * ratio
    return F0


def solve_bvp_version(x, Rd=10.0, beta_nu=1e3, alpha_over_ustar=1e-6, etaH=10.0, n=3000, tol=1e-6, guess=None):
    """選点法（scipy の solve_bvp）で解く。射撃法は壁ぎわの勾配 𝒫'(0) ~ R β_ν で桁落ちするため。"""
    from scipy.integrate import solve_bvp
    R = 1.0 / x
    eta0 = x * Rd
    b = Base(R, eta0, beta_nu, etaH)
    f = rhs_factory(b)
    eps = b.eps
    ratio = alpha_over_ustar
    Up0, Pp0 = b.Up[0], b.Pp[0]
    # 尺度: Φ と F は q0 の単位なので 𝒫' の大きさに比例しうる。Φ を |Pp0| で割って扱う
    sc = abs(Pp0)

    def fun(s, Y):
        eta = np.exp(s) - eps
        eta = np.maximum(eta, 0.0)
        Z = Y[:6] + 1j * Y[6:]
        Z = Z.copy(); Z[4] *= sc; Z[5] *= 1.0
        out = np.empty((6, s.size), complex)
        for j in range(s.size):
            out[:, j] = (eta[j] + eps) * f(eta[j], Z[:, j])
        out[4] /= sc
        return np.vstack([out.real, out.imag])

    def bc(ya, yb):
        za = ya[:6] + 1j * ya[6:]
        zb = yb[:6] + 1j * yb[6:]
        r = np.array([za[0] + Up0, za[1], za[5] - ratio * (Pp0 + sc * za[4]), zb[1], zb[2], zb[5]])
        return np.concatenate([r.real, r.imag])

    s = np.linspace(np.log(eps), np.log(etaH + eps), n)
    y0 = np.zeros((12, s.size)) if guess is None else guess
    sol = solve_bvp(fun, bc, s, y0, tol=tol, max_nodes=200000)
    Z0 = sol.y[:6, 0] + 1j * sol.y[6:, 0]
    F0 = Z0[5]
    return F0, sol


if __name__ == "__main__":
    import sys, time
    for x in [1e-5, 1e-4, 3e-4, 5.5e-4, 1e-3, 3e-3, 1e-2, 1e-1]:
        t = time.time()
        try:
            F0 = solve(x, Rd=10, alpha_over_ustar=1e-6)
            print(f"x={x:.1e}  νσ/(q0α) = {x*F0.real/1e-6: .3e}   νω/(q0α) = {x*F0.imag/1e-6: .3e}  ({time.time()-t:.1f}s)")
        except Exception as e:
            print(x, "失敗", e)
