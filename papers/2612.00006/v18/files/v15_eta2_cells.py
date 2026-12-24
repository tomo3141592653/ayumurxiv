"""#542 v15: rigorous coefficients of the covering condition on cells of scales (Section 4'''e).

For a cell [t_a, t_b] of t = log(b/2) and a level l, coef_l is a lower bound, valid for every
t in the cell, for 1 - U_l(x)/(D_l log 4) (and = 1 if the level is deep: r_l > t_b).  Then for a
profile y' = eps0 q (q >= 0, sum q = 1), (4'''.3) gives for every t in the cell

    (S'(b) - 1)/eps0 >= sum_l q_l coef_l - 26431 e^{-t_a}/eps0_lo.

Upper bounds for U_l(x)/(D_l log 4) (the smaller of the two is used):
  (X) Lemma X.3 + [Ax17, Prop. 6.1]:  e^g s/((1-e(s)) log 4) * [ int_{(t-log4)/s}^{t/s} omega
        + log4/(P-1) + 4 e^{-t/2} + 2 e(s)(t/s) e^{2e(s)} ],  s = log(P_l - 1) in [r_l - 2e^{-r_l}, r_l];
  (B) Bonferroni, even r (proof of Lemma X.2):  1 + e^g s/(1-e(s)) [ S^{r+1}/(r+1)! + 4 P^r/(x log 4) ],
        S = sum_{p<P} 1/p <= log s + B + e(s)  ([Ax17, Prop. 5.1] at P - 1).
The integral of omega over the window is bounded by F(t_a/s) - F((t_b - log 4)/s) + (Delta/s) sup omega,
F(w) = int_1^w omegabar, omegabar = omega on [1,3] (closed forms (F1), (F2)) and the step bounds of
(F3), (F4) on [3, oo).

Interval arithmetic: numpy float64 pairs (lo, hi); every +, -, *, / is rounded outward by one ulp
(the IEEE result is correctly rounded), every exp/log by 3 ulps (numpy/glibc: error < 1 ulp).
Level constants come from mpmath (60 digits) rounded outward.
"""
import numpy as np
from mpmath import mp, mpf, log as mlog, exp as mexp, euler, findroot, factorial as mfact

mp.dps = 60
INF = np.inf


def dn(x, k=1):
    for _ in range(k):
        x = np.nextafter(x, -INF)
    return x


def up(x, k=1):
    for _ in range(k):
        x = np.nextafter(x, INF)
    return x


def iv_const(v):
    """outward float interval around an mpmath value"""
    f = float(v)
    return (dn(f, 2), up(f, 2))


# ---- interval ops on (lo, hi) with numpy arrays or floats
def add(a, b):
    return dn(a[0] + b[0]), up(a[1] + b[1])


def sub(a, b):
    return dn(a[0] - b[1]), up(a[1] - b[0])


def mul(a, b):
    c = [a[0] * b[0], a[0] * b[1], a[1] * b[0], a[1] * b[1]]
    return dn(np.minimum(np.minimum(c[0], c[1]), np.minimum(c[2], c[3]))), \
        up(np.maximum(np.maximum(c[0], c[1]), np.maximum(c[2], c[3])))


def div(a, b):
    assert np.all(np.asarray(b[0]) > 0)
    return mul(a, (dn(1 / b[1]), up(1 / b[0])))


def iexp(a):
    return dn(np.exp(a[0]), 3), up(np.exp(a[1]), 3)


def ilog(a):
    assert np.all(np.asarray(a[0]) > 0)
    return dn(np.log(a[0]), 3), up(np.log(a[1]), 3)


def pt(x):
    return (x, x)


# ---- constants
EG = iv_const(mexp(euler))
EMG = iv_const(mexp(-euler))
LOG4 = iv_const(mlog(4))
LOG2 = iv_const(mlog(2))
BMER = iv_const(mpf("0.26149721284764278375542683860869585905156664826120"))
R1M = mlog(mpf(5) * 10**8)
H = mpf(1) / 100
USTAR = findroot(lambda u: 1 / (u - 1) - mlog(u - 1), mpf("2.76"))
OM_UST_UP = 0.5671433          # >= omega(u*) = 0.56714329040978... (checked in v15_eta2.py)
W3 = (1 + mlog(2)) / 3 - mpf("0.5608228")
OM3 = (1 + mlog(2)) / 3


def level_data(L):
    """r_l, s_lo = r_l - 2e^{-r_l}, logP_hi = r_l + e^{-r_l}, for l = 1..L (outward floats)"""
    r = np.empty((L, 2)); slo = np.empty((L, 2)); lph = np.empty((L, 2))
    for l in range(1, L + 1):
        rl = R1M * mexp(H * (l - 1))
        r[l - 1] = iv_const(rl)
        slo[l - 1] = iv_const(rl - 2 * mexp(-rl))
        lph[l - 1] = iv_const(rl + mexp(-rl))
    return (r[:, 0], r[:, 1]), (slo[:, 0], slo[:, 1]), (lph[:, 0], lph[:, 1])


# ---- omegabar on [3, oo): step values (upper bounds), k = 3, 4, ..., KMAX-1, then e^-g + tiny
KMAX = 80
OMK = []
for k in range(3, KMAX):
    b = mexp(-euler) + W3 * 24 / mfact(k + 1)
    if k == 3:
        b = min(b, OM3)
    OMK.append(b)
OMK_UP = np.array([float(up(float(v), 2)) for v in OMK])          # upper ends
# F(3) = log 3 + (log^2 3 - log^2 2)/2 + Li2(1/3) - Li2(1/2)  (closed form on [2,3])
from mpmath import polylog
F3M = mlog(3) + (mlog(3)**2 - mlog(2)**2) / 2 + polylog(2, mpf(1) / 3) - polylog(2, mpf(1) / 2)
F3 = iv_const(F3M)
CUMK_UP = np.concatenate([[0.0], np.cumsum(OMK_UP)])                 # sum of steps (upper; rounding below)
CUMK_LO = dn(CUMK_UP * (1 - 1e-14))
CUMK_UP = up(CUMK_UP * (1 + 1e-14))
LI2_HALF = iv_const(polylog(2, mpf(1) / 2))


def li2(z):
    """Li2(z) for z in [1/3, 1/2]: sum_{k<=50} z^k/k^2 + tail in [0, z^51/(51^2 (1-z))]"""
    acc = (np.zeros_like(z[0]), np.zeros_like(z[0]))
    zk = z
    for k in range(1, 51):
        acc = add(acc, div(zk, pt(float(k * k))))
        zk = mul(zk, z)
    tail = div(zk, mul(pt(2601.0), sub(pt(1.0), z)))
    return acc[0], up(acc[1] + tail[1], 1)


def F_point(w, which):
    """F(w) = int_1^w omegabar at a point array w (floats); which='lo' or 'hi' end returned"""
    w = np.asarray(w, float)
    out_lo = np.zeros_like(w); out_hi = np.zeros_like(w)
    m12 = (w > 1) & (w <= 2)
    if m12.any():
        lo, hi = ilog(pt(w[m12]))
        out_lo[m12], out_hi[m12] = lo, hi
    m23 = (w > 2) & (w <= 3)
    if m23.any():
        u = pt(w[m23])
        lu = ilog(u)
        val = add(lu, div(sub(mul(lu, lu), mul(LOG2, LOG2)), pt(2.0)))
        val = add(val, sub(li2(div(pt(1.0), u)), LI2_HALF))
        out_lo[m23], out_hi[m23] = val
    m3 = w > 3
    if m3.any():
        ww = w[m3]
        k = np.minimum(np.floor(ww).astype(int), KMAX)            # integer part (>= 3)
        frac = ww - k                                             # >= 0; for k = KMAX: the rest
        idx = k - 3
        last = np.where(k < KMAX, OMK_UP[np.minimum(idx, len(OMK_UP) - 1)], OMK_UP[-1])
        if which == "hi":
            v = up(F3[1] + CUMK_UP[idx] + up(frac * last, 1), 2)
            out_hi[m3] = v
        else:
            # the same function F (the integral of the step function omegabar), rounded down
            out_lo[m3] = dn(F3[0] + CUMK_LO[idx] + dn(frac * last, 1), 2)
    return out_lo if which == "lo" else out_hi


def sup_omegabar(a, b):
    """upper bound for omegabar on [a, b] (arrays of floats, a <= b)"""
    out = np.zeros_like(a)
    m = (a <= 2) & (b >= 1)
    out = np.where(m, np.maximum(out, up(1 / np.maximum(a, 1.0), 1)), out)
    m = (b >= 2) & (a <= 3)
    if m.any():
        lo2 = np.maximum(a, 2.0); hi2 = np.minimum(b, 3.0)
        lo2 = np.where(m, lo2, 2.5); hi2 = np.where(m, hi2, 2.5)
        def om23_up(u):
            v = div(add(pt(1.0), ilog(sub(pt(u), pt(1.0)))), pt(u))
            return v[1]
        us = float(USTAR)
        val = np.where(hi2 <= us - 1e-12, om23_up(hi2),
                       np.where(lo2 >= us + 1e-12, om23_up(lo2), OM_UST_UP))
        out = np.where(m, np.maximum(out, val), out)
    m = b >= 3
    if m.any():
        k0 = np.clip(np.floor(np.maximum(a, 3.0)).astype(int) - 3, 0, len(OMK_UP) - 1)
        out = np.where(m, np.maximum(out, OMK_UP[k0]), out)
    return out


def e_fn(s):
    """e(s) = 1/(20 s^3) + 3/(16 s^4), s an interval; e decreases, returns interval"""
    s3 = mul(mul(s, s), s)
    return add(div(pt(1.0), mul(pt(20.0), s3)), div(pt(3.0), mul(pt(16.0), mul(s3, s))))


LOGFACT = None


def logfact_table(n):
    global LOGFACT
    LOGFACT = np.array([iv_const(mlog(mfact(k))) for k in range(n + 1)])


def cell_coefs(ta, tb, lev, eps0_lo, nlev):
    """lower bounds coef_l (l = 1..nlev) for 1 - U_l/(D_l log 4) on the cell [ta, tb] (floats,
    ta < tb), and the deep flags.  lev = level_data(...)."""
    (rlo, rhi), (slo_lo, slo_hi), (lph_lo, lph_hi) = lev
    rlo, rhi = rlo[:nlev], rhi[:nlev]
    coef = np.ones(nlev)
    deep = rlo > tb
    idx = np.nonzero(~deep)[0]
    if len(idx) == 0:
        return coef, deep
    s = (slo_lo[idx], rhi[idx])                          # s = log(P-1) in [r - 2e^{-r}, r]
    s_low = pt(slo_lo[idx])
    e = e_fn(s_low)                                       # e(s) <= e(s_low)
    one_m_e = sub(pt(1.0), e)
    fac = div(mul(EG, pt(rhi[idx])), one_m_e)             # >= 1/D_l
    # (X): window integral
    Delta = up(tb - ta, 1)
    w_hi = up(ta / slo_lo[idx], 1)                         # t_a / s, s >= s_lo
    w_lo = dn(dn(tb - LOG4[1]) / rhi[idx], 1)              # (t_b - log4)/s, s <= r
    core = up(F_point(w_hi, "hi") - F_point(w_lo, "lo"), 1)
    a_rng = dn(dn(ta - LOG4[1]) / rhi[idx], 1)
    b_rng = up(tb / slo_lo[idx], 1)
    supw = sup_omegabar(a_rng, b_rng)
    Iw = up(core + up(up(Delta / slo_lo[idx], 1) * supw, 1), 1)
    Iw = np.maximum(Iw, 0.0)
    # errors of Lemma X.3: log4/(P-1) + 4 e^{-t/2} + 2 e(s)(t/s) e^{2 e(s)}
    eP = mul(LOG4, mul(pt(2.0), iexp(pt(-rlo[idx]))))      # 1/(P-1) <= 2 e^{-r}
    eX = mul(pt(4.0), iexp(pt(np.full(len(idx), -ta / 2))))
    eA = mul(mul(pt(2.0), e), mul(div(pt(np.full(len(idx), tb)), s_low), iexp(mul(pt(2.0), e))))
    errs = add(add(eP, eX), eA)
    RX = div(mul(fac, add(pt(Iw), errs)), LOG4)
    # (B): Bonferroni with an even r chosen in floats (any even r >= 0 is valid)
    S = add(add(ilog(s), BMER), e)                         # S <= log s + B + e(s)
    best = np.full(len(idx), INF)
    lp = lph_hi[idx]
    for marg in (25.0, 45.0, 80.0):
        rr = np.floor((ta - marg) / lp / 2) * 2
        rmax = ((len(LOGFACT) - 3) // 2) * 2                    # even cap
        rr = np.clip(rr, 0, rmax).astype(int)
        assert np.all(rr % 2 == 0)                               # Bonferroni needs an even r
        ok = rr >= 2
        if not ok.any():
            continue
        rrf = rr.astype(float)
        t1 = iexp(sub(mul(pt(rrf + 1), ilog(S)), (LOGFACT[rr + 1, 0], LOGFACT[rr + 1, 1])))
        t2 = div(mul(pt(4.0), iexp(sub(pt(up(rrf * lp, 1)), pt(np.full(len(idx), ta))))), LOG4)
        RB = add(pt(1.0), mul(fac, add(t1, t2)))
        best = np.where(ok, np.minimum(best, RB[1]), best)
    Rbar = np.minimum(RX[1], best)
    coef[idx] = dn(1.0 - Rbar, 1)
    return coef, deep
