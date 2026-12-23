"""#542 v15: checks every numerical claim of Section 4'''e (Theorem Z) of version 15.

Run in the folder of the files, after v15_eta2_build.py (which writes v15_cells.npz, about 8 minutes);
it reads v15_cells.npz and v15_profile.txt (the profile of Theorem Z) from the current folder:
  python v15_eta2.py > v15_eta2.out

Part 1 (cells, t in [r_1, T1]): for every cell, the rigorous coefficients of v15_cells.npz times the
  profile q give a positive lower bound for (S'(b) - 1)/eps0.  Float sums are bounded with an explicit
  rounding allowance; the coefficients are rigorous lower bounds (v15_eta2_cells.py).
Part 2 (t >= T1; T1 = 1e5 is the T_2 of the paper): Lemma Y.2-Y.4'' (Section 4'''d) with the tail G'(r) = eps0 q_tail (r_{L0+1}/r)^2
  as the only middle levels; mpmath.iv (50 digits, outward rounding).  The functions kappa_table,
  margin, sup_omega are copied from v14_eta_better.py.
Part 3: the budget sum delta' and the gain eta = sum_l (y_l - y'_l) h(P_l), and C + eta.
"""
import os
import numpy as np
from fractions import Fraction
from mpmath import iv, mp, mpf, findroot, log as mlog

HERE = os.path.dirname(os.path.abspath(__file__))
iv.dps = 50
mp.dps = 50
I = iv.mpf
nfail = 0


def check(label, ok, value=""):
    global nfail
    if not ok:
        nfail += 1
    print(("OK   " if ok else "FAIL ") + label + ("   " + value if value else ""), flush=True)


def s_(x, n=10):
    return mp.nstr(mpf(x.mid.a), n)


def lo(x, n=10):
    return mp.nstr(mpf(x.a), n)


def hi(x, n=10):
    return mp.nstr(mpf(x.b), n)


def pw(x, y):
    return iv.exp(y * iv.log(x))


LOG4 = iv.log(I(4))
EG = iv.exp(iv.euler)
E = iv.exp(I(1))
H = I(1) / 100
C4 = I(31) / 2048
EPS0 = I(["0.000108893450058169", "0.000108893450246218"])
R1 = iv.log(I(5) * 10**8)
W3 = (1 + iv.log(I(2))) / 3 - I("0.5608228")
C_LOW = I("0.0248135315")
OLD_MEAN_R = I("106.137710831427827998")      # sum_l (y_l/eps0) r_l  (Prop. 4'.4 (iii))
OLD_H_ERR = I("7.855e-5")                      # sum_l (y_l/eps0)|h(P_l) - (r_l - gamma)|  (same)


def e_fn(s):
    return 1 / (20 * s**3) + I(3) / (16 * s**4)


def r_level(l):
    return R1 * iv.exp(H * (l - 1))


# ======================================================================= profile
D = np.load("v15_cells.npz")
M, RHS, EDGES, L0, LMAX = D["M"], D["rhs"], D["edges"], int(D["L0"]), int(D["LMAX"])
K = np.zeros(L0, dtype=np.int64)
with open("v15_profile.txt") as f:
    for line in f:
        if line.startswith("#"):
            continue
        a, b = line.split()
        K[int(a) - 1] = int(b)
QF = [Fraction(int(k), 2**50) for k in K]
QT = Fraction(1) - sum(QF)
q = K / 2.0**50                                  # exact floats (k < 2^53)
print("== the profile ==")
check("q_l = k_l/2^50 >= 0 exactly representable", bool(np.all(K >= 0)) and bool(np.all(K < 2**53)))
check("q_tail = 1 - sum_{l<=L0} q_l > 0", QT > 0, "%.6e" % float(QT))
QTI = I(QT.numerator) / I(QT.denominator)
print("   q_1 = %.8f, levels with q_l > 0: %d of %d, q_tail = %.6e" % (q[0], int((K > 0).sum()), L0, float(QT)))

# ======================================================================= Part 1: the cells
print("== Part 1: cells of t in [r_1, T1] (v15_eta2_build.py) ==")
# float(QT) may round: use a lower bound for the tail column when its coefficient is >= 0, upper when < 0
qt_lo = np.nextafter(float(QT), -np.inf)
qt_hi = np.nextafter(float(QT), np.inf)
prod = M[:, :L0] * q[None, :]
tailc = M[:, L0]
tailp = np.where(tailc >= 0, tailc * qt_lo, tailc * qt_hi)
tot = prod.sum(axis=1) + tailp
allow = (L0 + 2) * 2.0**-52 * (np.abs(prod).sum(axis=1) + np.abs(tailp)) * 2 + 1e-300
slack = tot - allow - RHS
nc = len(RHS)
check("cells: first edge %.12f <= r_1, last edge %.1f >= 1e5, %d contiguous cells" % (EDGES[0], EDGES[-1], nc),
      mpf(EDGES[0]) <= R1.a and EDGES[-1] >= 1e5 and bool(np.all(np.diff(EDGES) > 0)) and len(EDGES) == nc + 1)
imin = int(np.argmin(slack))
check("every cell: sum_l q_l coef_l - 26431 e^{-t_a}/eps0 > 0", bool(np.all(slack > 0)),
      "min %.4e at t in [%.4f, %.4f]" % (slack[imin], EDGES[imin], EDGES[imin + 1]))
# relative slack: compare with the deep mass of the cell (information)
for tt in (20.1, 21, 25, 30, 40, 60, 100, 300, 1000, 1e4, 9e4):
    i = int(np.searchsorted(EDGES, tt)) - 1
    print("   t=%-8g slack/eps0 >= %.4e" % (tt, slack[i]))

# ======================================================================= Part 3a: budget
print("== Part 3: budget and gain ==")
sum_delta = I(0)
mean_r = I(0)
herr = I(0)
for l in range(1, L0 + 1):
    if K[l - 1] == 0:
        continue
    ql = I(int(K[l - 1])) / I(2)**50
    rl = r_level(l)
    slo = rl - 2 * iv.exp(-rl)
    sum_delta += ql * EG * rl / ((1 - e_fn(slo)) * LOG4)
    mean_r += ql * rl
    herr += ql * (I(3) / (40 * slo**2) + 1 / (4 * slo**3) + (slo + 1) / (iv.exp(slo) - 1) + 2 * iv.exp(-rl))
rT = r_level(L0 + 1)
geo = (1 - iv.exp(-2 * H)) / (1 - iv.exp(-H))            # sum_k e^{kh}(e^{-2kh} - e^{-2(k+1)h})
sTlo = rT - 1
sum_delta += QTI * EG * rT * geo / ((1 - e_fn(sTlo)) * LOG4)
mean_r += QTI * rT * geo
herr += QTI * (I(3) / (40 * sTlo**2) + 1 / (4 * sTlo**3) + (sTlo + 1) / (iv.exp(sTlo) - 1) + 2 * iv.exp(-sTlo))
SUMD = EPS0.b * sum_delta
check("sum delta' = sum y'/(D log 4) < 0.0045 < c4 = 31/2048", (EPS0 * sum_delta).b < I("0.0045").a < C4.a,
      hi(EPS0 * sum_delta))
print("   mean depth sum q_l r_l = %s (old: 106.1377108314)" % s_(mean_r, 12))
print("   sum q_l |h(P_l) - (r_l - gamma)| <= %s" % hi(herr, 6))
eta = EPS0.a * (OLD_MEAN_R - OLD_H_ERR - mean_r - herr)
check("eta = sum (y - y') h(P_l) > 0", eta.a > 0, lo(eta, 10))
CPE = C_LOW + eta
check("C + eta >= 0.0248135315 + eta", CPE.a > 0, lo(CPE, 10))
ceiling_b = EPS0.b * (OLD_MEAN_R + OLD_H_ERR - R1 + I("0.001"))
print("   ceiling (b) of Prop. Y.6: eta <= %s; achieved fraction >= %s" % (hi(ceiling_b, 6), lo(eta / ceiling_b, 5)))

# ======================================================================= Part 2: t >= T1
print("== Part 2: t >= T1 (Lemmas Y.2-Y.4'' with the tail as middle levels) ==")
USTAR = findroot(lambda u: 1 / (u - 1) - mlog(u - 1), mpf("2.76"))
UST = I([USTAR - mpf("1e-40"), USTAR + mpf("1e-40")])
OM_UST = I("0.5671433")


def om23(u):
    return (1 + iv.log(u - 1)) / u


gL = 1 / (I(UST.a) - 1) - iv.log(I(UST.a) - 1)
gR = 1 / (I(UST.b) - 1) - iv.log(I(UST.b) - 1)
check("u* bracket and omega(u*) <= 0.5671433 (used also in v15_eta2_cells.py)",
      gL.a > 0 and gR.b < 0 and om23(UST).b <= OM_UST.a, s_(om23(UST), 13))


def sup_omega(a, b):
    al, bh = I(a.a), I(b.b)
    out = 0
    if al.a < 1:
        out = 1
    if al.a <= 2 and bh.b >= 1:
        out = max(out, (1 / max(al, I(1))).b)
    if bh.b >= 2 and al.a <= 3:
        lo2, hi2 = max(al, I(2)), min(bh, I(3))
        if hi2.b <= UST.a:
            m = om23(hi2).b
        elif lo2.a >= UST.b:
            m = om23(lo2).b
        else:
            m = OM_UST.b
        out = max(out, m)
    if bh.b > 3:
        out = max(out, om23(I(3)).b)
    return I(out)


def kappa_table(eps, step12=I(1) / 400, step23=I(1) / 100):
    R = []
    c = I(1)
    while c.a < 2:
        d = I(min((c + step12).b, 2))
        R.append((c, d, max(EG * sup_omega(c - eps, d + eps) - 1, I(0))))
        c = d
    c = I(2)
    while c.a < 3:
        d = I(min((c + step23).b, 3))
        R.append((c, d, max(EG * sup_omega(c - eps, d + eps) - 1, I(0))))
        c = d
    R.append((I(3), I(4), EG * om23(I(3) - eps) - 1))
    for k in range(4, 400):
        R.append((I(k), I(k + 1), EG * W3 * I(24) / iv.factorial(k)))
    kap = [I(r[2].b) for r in R]
    for i in range(len(kap) - 2, -1, -1):
        kap[i] = I(max(kap[i].b, kap[i + 1].b))
    return [(R[i][0], R[i][1], kap[i]) for i in range(len(R))]


def margin(tab, b):
    out = (1 + tab[0][2]) * iv.exp(-b * H)
    for i in range(len(tab)):
        kn = tab[i + 1][2] if i + 1 < len(tab) else I(0)
        out -= (tab[i][2] - kn) * pw(tab[i][1], b)
    out -= 2 * EG * W3 * I(24) / iv.factorial(400) * pw(I(401), b)
    return out


T1 = I(10)**5
rho, cc, BP = I(5), I(6), I(2)
t = T1
L = iv.log(t)
V = cc * L
theta = (rho * (L + 1) + 2) * (1 / (cc * L) + 1 / t)
rhop = rho * iv.log(rho / E)
eps_t = LOG4 * cc * L / t + I("1e-100")
smin = t / (cc * L) - 1
sig = I(1) / 20 + I(3) / (16 * smin)
es = sig / smin**3
c0 = EG * (1 / (1 - es)) * iv.exp(2 * es) * (sig / t + (I("1e-6") + 2 * sig) / LOG4)
sN = (pw(smin, I(4)) * LOG4 * iv.exp(-smin) + 4 * pw(t, I(4)) * iv.exp(-t / 2)) / t
check("the cells reach T1 = 1e5", EDGES[-1] >= 1e5)
check("T1/(c log T1) > r_{L0+1}: every level l <= L0 is shallow for t >= T1",
      (t / (cc * L)).a > rT.b, "%s > %s" % (lo(t / (cc * L)), hi(rT)))
check("theta(T1) < 0.95", theta.b < I("0.95").a, s_(theta))
check("rho log(rho/e) > beta' + 0.5", rhop.a > (BP + I("0.5")).b, s_(rhop))
check("eps_T1 <= 3e-3", eps_t.b <= I("3e-3").a, s_(eps_t))
check("s^4 N_P/t < 1e-6 at s_min", sN.b < I("1e-6").a)
Gt = EPS0.a * QTI * rT**2 / t**2                  # G'(t) = eps0 q_tail (r_{L0+1}/t)^2
mid = c0 * (1 + I("1e-9")) * (1 - iv.exp(-BP * H)) / (1 - iv.exp(-(BP + 3) * H)) * pw(V, BP + 3) / t**2
sh = SUMD * (LOG4 * pw(E * t, -rhop) + 4 * iv.exp(-(1 - theta) * t)) / Gt
bterm = 26431 * iv.exp(-t) / Gt
TAB = kappa_table(I("3e-3"))
m2 = margin(TAB, BP)
check("m(2) > 0.17", m2.a > I("0.17").b, s_(m2))
tot = m2 - mid - sh - bterm
print("   R_mid(T1) <= %s, R_sh(T1) <= %s, 26431e^-t/G' <= %s" % (hi(mid, 6), hi(sh, 6), hi(bterm, 6)))
check("m(2) - R_mid - R_sh - 26431e^{-t}/G'(t) > 0 at T1 (each error decreases in t)", tot.a > 0, lo(tot))

print("\n%d failed" % nfail)
