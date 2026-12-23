"""#542 v15, Remark 4‴e (2): exploratory LP (floats, not a proof): how far can the shave profile y' be moved shallower?

minimize sum y'_l r_l  s.t.  y' >= 0, sum y' = eps0, and for each scale t on a grid
   sum_l y'_l (1 - Rbar_l(t)) >= 26431 e^{-t}
where Rbar_l(t) is an upper bound for U_l(x)/(D_l log 4) (0 for deep levels r_l > t).
Levels l > LF follow a fixed power tail of exponent BT with free amplitude g.
errfac scales the Lemma X.3 error 2e(s)(t/s)e^{2e(s)}; errfac=0 is the error-free ideal.
"""
import sys
import numpy as np
from scipy.optimize import linprog
from scipy.special import gammaln

EG = np.exp(np.euler_gamma)
EPS0 = 1.08893450058e-4
R1 = np.log(5e8)
H = 0.01
LOG4 = np.log(4)

# ---- Buchstab omega on a grid
du = 1e-4
U = np.arange(1, 60 + du / 2, du)
om = np.zeros_like(U)
m1 = U <= 2
om[m1] = 1 / U[m1]
k = int(round(1 / du))
uw = U * om
for i in range(len(U)):
    if U[i] > 2:
        # (u w)' = w(u-1): trapezoid
        uw[i] = uw[i - 1] + 0.5 * du * (om[i - k] + om[i - 1 - k])
        om[i] = uw[i] / U[i]
CRUDE = False
if "--crude" in sys.argv:
    CRUDE = True
    W3 = (1 + np.log(2)) / 3 - 0.5608228
    from math import factorial
    for kk in range(3, 60):
        mk = (U >= kk) & (U < kk + 1)
        bound = np.exp(-np.euler_gamma) + W3 * 24 / factorial(kk + 1)
        if kk == 3:
            bound = min(bound, (1 + np.log(2)) / 3)
        om[mk] = bound
cum = np.concatenate([[0], np.cumsum(0.5 * du * (om[1:] + om[:-1]))])


def Om_int(a):
    """int_1^a omega, a array (omega=0 below 1, = e^-gamma beyond 60)"""
    a = np.asarray(a, float)
    out = np.where(a <= 1, 0.0, 0.0)
    inside = (a > 1) & (a <= U[-1])
    out = np.where(inside, np.interp(a, U, cum), out)
    big = a > U[-1]
    out = np.where(big, cum[-1] + (a - U[-1]) * np.exp(-np.euler_gamma), out)
    return out


def e_fn(s):
    return 1 / (20 * s**3) + 3 / (16 * s**4)


def rbar(t, r, errfac, bonf=True):
    """upper bound for U/(D log4) at scale t for a level with log P ~ r (array r <= t)."""
    s = r
    e = e_fn(s)
    avg = (Om_int(t / s) - Om_int((t - LOG4) / s)) * s / LOG4
    xb = EG / (1 - e) * avg + EG * s / ((1 - e) * LOG4) * (
        LOG4 / np.exp(s) + 4 * np.exp(-t / 2) + errfac * 2 * e * (t / s) * np.exp(2 * e))
    if not bonf:
        return xb
    S = np.log(s) + 0.2615 + 1 / s**2
    best = np.full_like(s, np.inf)
    for rr in range(2, 400, 2):
        val = np.exp((rr + 1) * np.log(S) - gammaln(rr + 2)) + 4 * np.exp(rr * (s + 1e-9) - t) / LOG4
        best = np.minimum(best, val)
    bb = 1 + EG * s / (1 - e) * best
    return np.minimum(xb, bb)


def old_profile(L):
    l = np.arange(1, L + 1)
    beta = np.where(l <= 290, 1.17, 1.3)
    B = np.cumsum(beta)
    Z = np.exp(-H * B)
    Zp = np.concatenate([[1], Z[:-1]])
    return EPS0 * (Zp - Z)


def solve(LF=733, BT=2.0, LT=1500, tmax=None, errfac=1.0, tstep=0.002, bonf=True, verbose=True, mu=0.0):
    l = np.arange(1, LT + 1)
    r = R1 * np.exp((l - 1) * H)
    if tmax is None:
        tmax = r[LF - 1] * 3
    ts = R1 * np.exp(np.arange(0, np.log(tmax / R1), tstep)) + 1e-9
    # tail shape: G'(r) = (r / r_{LF+1})^{-BT} for the levels > LF
    rt = r[LF:]
    Gt = (rt / rt[0]) ** (-BT)
    Gt1 = np.concatenate([Gt[1:], [0]])
    tau = Gt - Gt1  # mass 1 in total (approximately, truncated)
    tau[-1] = Gt[-1]  # put the remainder in the last level (deep at every t<=tmax)
    nv = LF + 1
    Amat = np.zeros((len(ts), nv))
    for i, t in enumerate(ts):
        coef = np.ones(LT) * (1 - mu)
        mid = r <= t
        if mid.any():
            coef[mid] = 1 - rbar(t, r[mid], errfac, bonf)
        Amat[i, :LF] = coef[:LF]
        Amat[i, LF] = coef[LF:] @ tau
    rhs = 26431 * np.exp(-ts) * 2 / 2  # 52862/b, b = 2e^t
    # objective for the tail: its mean r over the infinite power tail
    rinf = R1 * np.exp((np.arange(LF + 1, LF + 20001) - 1) * H)
    Ginf = (rinf / rinf[0]) ** (-BT)
    c = np.concatenate([r[:LF], [rinf @ (Ginf - np.concatenate([Ginf[1:], [0]]))]])
    res = linprog(c, A_ub=-Amat, b_ub=-rhs / EPS0, A_eq=np.ones((1, nv)), b_eq=[1.0],
                  bounds=[(0, None)] * nv, method="highs")
    if res.status != 0:
        if verbose:
            print("LP status", res.status, res.message)
        return None
    y = res.x * EPS0
    res.fun = res.fun * EPS0
    old_obj = 106.137710831 * EPS0
    gain = old_obj - res.fun
    if verbose:
        print(f"LF={LF} BT={BT} errfac={errfac} bonf={bonf}: mean r' = {res.fun/EPS0:.3f}, old {old_obj/EPS0:.3f}, "
              f"gain eta ~ {gain:.4e}")
    return y, r, ts, Amat, res


if __name__ == "__main__":
    # python v15_eta2_explore.py            (Buchstab omega itself; output v15_eta2_explore.out)
    # python v15_eta2_explore.py --crude    (the step bound omegabar of Section 4‴e)
    for ef in [0.0, 1.0]:
        for mu in [0.0, 0.05]:
            solve(errfac=ef, mu=mu)
