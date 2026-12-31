"""Erdos #542, ayumuRxiv:2612.00006v14, Section 4'''d: a larger explicit eta (Theorems Y and G, Proposition Y.6) (checks every numerical claim of the section).

Run:  python v14_eta_better.py   (needs mpmath; output: v14_eta_better.out)

Every quantity is an mpmath.iv interval (outward rounding, 50 digits); a claim "X < Y" is accepted
only if sup X < inf Y.  Claims needed for all t >= t_min are checked at t_min; the text gives the
monotonicity argument for each.  The script ends with a coarse grid printed as a sanity check only.

Inputs from the paper (Sections 2, 4', 4''' and Lemma III):
  eps0 >= 0.000108893450058169 (Prop. 4'.4 (i)); P_1 = 5e8, h = 1/100, r_l = log(P_1) e^{(l-1)h},
  P_l = ceil(e^{r_l}); beta = 1.3 for l > 290, so eps0 Z_l = A r_{l+1}^{-1.3} (l >= 290), (4'''.4);
  A = eps0 e^{0.377} r_1^{1.3}; c4 = 31/2048; sum delta_l < 0.014851 (Lemma III);
  A_4^base(b) >= 1 + eps0 - 52862/b for b >= 1e9;  e(s) = 1/(20 s^3) + 3/(16 s^4) [Ax17];
  Buchstab facts (F1)-(F4) of Lemma X.4, W_3 = (1 + log 2)/3 - 0.5608228.
"""
from mpmath import iv, mp, mpf, findroot, log as mlog

iv.dps = 50
mp.dps = 50
I = iv.mpf

LOG4 = iv.log(I(4))
EG = iv.exp(iv.euler)
EMG = 1 / EG
E = iv.exp(I(1))
H = I(1) / 100
BETA = I("1.3")
C4 = I(31) / 2048
SUMDELTA = I("0.014851")
EPS0 = I(["0.000108893450058169", "0.000108893450246218"])
R1 = iv.log(I(5) * 10**8)
A = EPS0 * iv.exp(I("0.377")) * iv.exp(BETA * iv.log(R1))
W3 = (1 + iv.log(I(2))) / 3 - I("0.5608228")

nfail = 0


def check(label, ok, value=""):
    global nfail
    if not ok:
        nfail += 1
    print(("OK   " if ok else "FAIL ") + label + ("   " + value if value else ""))


def pw(x, y):
    return iv.exp(y * iv.log(x))


def e_fn(s):
    return 1 / (20 * s**3) + I(3) / (16 * s**4)


def s_(x, n=10):
    return mp.nstr(mpf(x.mid.a), n)


def r_level(l):
    return R1 * iv.exp(H * (l - 1))


def least_level(tmin):
    l = 291
    while not (r_level(l).a >= tmin):
        l += 1
    return l


# ---------------------------------------------------------------- Buchstab: omega on [2,3]
USTAR = findroot(lambda u: 1 / (u - 1) - mlog(u - 1), mpf("2.76"))
UST = I([USTAR - mpf("1e-40"), USTAR + mpf("1e-40")])
gU = 1 / (UST - 1) - iv.log(UST - 1)
OM_UST = I("0.5671433")                 # >= omega(u*) (checked below)


def om23(u):
    """omega(u) = (1 + log(u-1))/u on [2,3]"""
    return (1 + iv.log(u - 1)) / u


def sup_omega(a, b):
    """an upper bound for omega on [a, b] (a, b intervals; we use inf a and sup b),
    1 - 1e-2 <= a < b <= 4 + 1e-2, from (F1)-(F4)"""
    al, bh = I(a.a), I(b.b)
    out = 0
    if al.a < 1:
        out = 1                                          # omega = 0 below 1, omega <= 1 (F1)
    if al.a <= 2 and bh.b >= 1:                          # omega = 1/u on [1,2]
        out = max(out, (1 / max(al, I(1))).b)
    if bh.b >= 2 and al.a <= 3:                          # (F2) on [2,3]
        lo2, hi2 = max(al, I(2)), min(bh, I(3))
        if hi2.b <= UST.a:
            m = om23(hi2).b                              # increasing on [2, u*]
        elif lo2.a >= UST.b:
            m = om23(lo2).b                              # decreasing on [u*, 3]
        else:
            m = OM_UST.b
        out = max(out, m)
    if bh.b > 3:
        out = max(out, om23(I(3)).b)                     # omega <= omega(3) on [3,4] (F3) and on [4,5] (F4)
    return I(out)


def kappa_table(eps, step12=I(1) / 400, step23=I(1) / 100):
    """rows [c_i, c_{i+1}) covering [1, oo) and kappa_i >= Phi_eps on row i; then the nonincreasing
    envelope.  Rows k >= 4: e^gamma W_3 4!/k! (Lemma X.4).  Returned as (c_i, c_{i+1}, kbar_i)."""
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
    k4 = EG * om23(I(3) - eps) - 1       # [3,4): window inside [3-eps, 4+eps], omega <= omega(3-eps) (F2,F3,F4)
    R.append((I(3), I(4), k4))
    for k in range(4, 400):
        R.append((I(k), I(k + 1), EG * W3 * I(24) / iv.factorial(k)))
    kap = [I(r[2].b) for r in R]                         # upper ends, as exact numbers
    for i in range(len(kap) - 2, -1, -1):
        kap[i] = I(max(kap[i].b, kap[i + 1].b))
    return [(R[i][0], R[i][1], kap[i]) for i in range(len(R))]


def margin(tab, b):
    """(1 + kbar_1) e^{-b h} - sum_i (kbar_i - kbar_{i+1}) c_{i+1}^b, with the rows beyond the
    table (k >= 400) bounded by 2 kbar_400 401^b (the terms decrease faster than ratio 1/2)."""
    out = (1 + tab[0][2]) * iv.exp(-b * H)
    for i in range(len(tab)):
        kn = tab[i + 1][2] if i + 1 < len(tab) else I(0)
        dk = tab[i][2].b - kn.b                         # >= 0: kbar is a nonincreasing envelope of upper ends
        out -= I(dk) * pw(tab[i][1], b)
    out -= 2 * EG * W3 * I(24) / iv.factorial(400) * pw(I(401), b)
    return out


# ---------------------------------------------------------------- error terms at t = t_min
def errors(tmin, b, rho, c, Gscale):
    """returns dict of the error bounds of Lemma Y.2 at t = tmin, relative to G'(t).
    Gscale: lower bound for t^{b} G'(t)/A at t = tmin divided by tmin^{b-1.3}... see text:
    for the tail profile G'(t) >= A tmin^{b-1.3} t^{-b}, i.e. we pass b and use r0 >= tmin."""
    t = I(tmin)
    L = iv.log(t)
    V = c * L
    out = {}
    out["theta"] = (rho * (L + 1) + 2) * (1 / (c * L) + 1 / t)
    out["rho'"] = rho * iv.log(rho / E)
    out["eps_t"] = LOG4 * c * L / t + I("1e-100")
    out["mid_floor"] = t / (c * L)                  # every middle level has r > this
    smin = t / (c * L) - 1
    out["smin"] = smin
    sig = I(1) / 20 + I(3) / (16 * smin)            # s^3 e(s) <= sig for s >= smin
    es = sig / smin**3
    fac = 1 / (1 - es) * iv.exp(2 * es)
    tau = I("1e-6")                                 # s N_P(x) <= tau t/s^3 (checked)
    out["sN"] = (pw(smin, I(4)) * LOG4 * iv.exp(-smin) + 4 * pw(t, I(4)) * iv.exp(-t / 2)) / t
    c0 = EG * fac * (sig / t + (tau + 2 * sig) / LOG4)
    out["c0"] = c0
    G = Gscale(t)                                   # lower bound for G'(t)
    mid = c0 * (1 + I("1e-9")) * (1 - iv.exp(-b * H)) / (1 - iv.exp(-(b + 3) * H)) * pw(V, b + 3) / t**2
    out["mid"] = mid
    sh = SUMDELTA * (LOG4 * pw(E * t, -out["rho'"]) + 4 * iv.exp(-(1 - out["theta"]) * t)) / G
    out["sh"] = sh
    out["b"] = 26431 * iv.exp(-t) / G
    return out


# ================================================================= main
print("== constants ==")
check("A > 7.8148e-3", A.a > I("7.8148e-3").b, s_(A))
gL = 1 / (I(UST.a) - 1) - iv.log(I(UST.a) - 1)
gR = 1 / (I(UST.b) - 1) - iv.log(I(UST.b) - 1)
check("u* root bracket: g(left) > 0 > g(right), g decreasing", gL.a > 0 and gR.b < 0, mp.nstr(USTAR, 12))
check("omega(u*) <= 0.5671433", om23(UST).b <= OM_UST.a, s_(om23(UST), 13))
check("e^gamma W3 <= 0.00634", (EG * W3).b <= I("0.00634").a, s_(EG * W3))
r290 = r_level(290)
check("r_290 < 360.41", r290.b < I("360.41").a, s_(r290))

PARAMS = dict(tmin=I(3) * 10**4, rho=I(5), c=I(6), beta=I("2.0"))
tmin, rho, cc, BP = PARAMS["tmin"], PARAMS["rho"], PARAMS["c"], PARAMS["beta"]
print("== parameters: t_min = %s, rho = %s, c = %s, beta' = %s ==" % (s_(tmin), s_(rho), s_(cc), s_(BP)))

J0 = least_level(tmin.b)
r0 = r_level(J0)
print("   J0 = %d, r_J0 = %s, r_{J0-1} = %s" % (J0, s_(r0, 12), s_(r_level(J0 - 1), 12)))
check("r_{J0-1} < t_min <= r_J0", r_level(J0 - 1).b < tmin.a and r0.a >= tmin.b)

# ---------------------------------------------------------------- the error terms at t_min
print("== Lemma Y.2 errors at t = t_min (each decreases in t, see text) ==")
Gtail = lambda t: A * pw(tmin, BP - BETA) * pw(t, -BP)       # G'(t) >= A r0^{b-1.3} t^{-b}, r0 >= tmin
ER = errors(tmin, BP, rho, cc, Gtail)
check("theta = (rho(L+1)+2)(1/(cL)+1/t) < 0.95", ER["theta"].b < I("0.95").a, s_(ER["theta"]))
check("rho log(rho/e) > beta' + 0.5", ER["rho'"].a > (BP + I("0.5")).b, s_(ER["rho'"]))
check("t/(c log t) > r_290 (middle levels have l >= 291)", ER["mid_floor"].a > r290.b, s_(ER["mid_floor"]))
check("s_min = t/(c log t) - 1 >= 360", ER["smin"].a >= 360, s_(ER["smin"]))
check("eps_t <= 3e-3 (the eps of the table)", ER["eps_t"].b <= I("3e-3").a, s_(ER["eps_t"]))
check("s^4 N_P / t < 1e-6", ER["sN"].b < I("1e-6").a, mp.nstr(mpf(ER["sN"].b), 5))
check("c0 < 0.13", ER["c0"].b < I("0.13").a, s_(ER["c0"]))
print("   middle error / G'(t)  <= %s" % mp.nstr(mpf(ER["mid"].b), 6))
print("   shallow error / G'(t) <= %s" % mp.nstr(mpf(ER["sh"].b), 6))
print("   52862/b / G'(t)       <= %s" % mp.nstr(mpf(ER["b"].b), 6))

# ---------------------------------------------------------------- the kappa table and the margins
print("== Abel margins (Lemma Y.3) ==")
EPS = I("3e-3")
TAB = kappa_table(EPS)
print("   rows: %d,  kbar_1 = %s" % (len(TAB), s_(TAB[0][2])))
m_tail = margin(TAB, BP)
check("margin(beta') > 0", m_tail.a > 0, s_(m_tail))
tot_tail = m_tail - ER["mid"] - ER["sh"] - ER["b"]
check("margin(beta') - errors > 0  [Theorem Y covering]", tot_tail.a > 0, s_(tot_tail))
m13 = margin(TAB, BETA)
check("margin(1.3) (original chain)", m13.a > 0, s_(m13))
Gorig = lambda t: A * pw(t, -BETA)
ER13 = errors(tmin, BETA, rho, cc, Gorig)
tot13 = m13 - 2 * ER13["mid"] - ER13["sh"] - ER13["b"]
check("margin(1.3) - 2 mid - sh - b > 0.5", tot13.a > I("0.5").b, s_(tot13))

# ---------------------------------------------------------------- Theorem Y: eta for the power tail
print("== Theorem Y (tail beyond r_J0 with exponent beta') ==")
eu = 2 * e_fn(r0 - 1) + 2 * I("1e-100") / r0
eta_tail = A * pw(r0, -I("0.3")) * iv.exp(-H) * (H - eu) * (
    1 / (iv.exp(I("0.3") * H) - 1) - 1 / (iv.exp((BP - 1) * H) - 1))
check("eta (power tail) lower bound", eta_tail.a > 0, mp.nstr(mpf(eta_tail.a), 8))
# budget: sum delta' <= sum delta (shown in text), and y' >= 0
ceil_tail = A * pw(r0, -I("0.3")) * (H + 2 * e_fn(r0 - 1) + 2 / r0) * iv.exp(H) * (1 + 1 / r0) * (
    1 / (1 - iv.exp(-I("0.3") * H)))
print("   ceiling for changes on levels >= J0 (Prop. Y.6): eta <= %s" % mp.nstr(mpf(ceil_tail.b), 8))
print("   ratio achieved / ceiling >= %s" % mp.nstr(mpf((eta_tail / ceil_tail).a), 5))

# ---------------------------------------------------------------- Theorem G: Gemini's two-level move with v = y_{J+1}
print("== Theorem G (two levels, v = y_{J+1}) ==")
for J in (J0, 1083):
    rJ, rJ1 = r_level(J), r_level(J + 1)
    yJ1 = A * (1 - iv.exp(-BETA * H)) * pw(rJ1, -BETA)
    need = (1 + TAB[0][2]) * yJ1                      # loss at t in [r_J, r_{J+1})
    have = tot13 * A * pw(rJ1, -BETA)                 # Abel bound >= tot13 * G(t) >= tot13 * G(r_{J+1})
    check("J=%d: (1+kbar_1) y_{J+1} < (margin - errors) G(r_{J+1})" % J, need.b < have.a,
          "%s < %s" % (mp.nstr(mpf(need.b), 6), mp.nstr(mpf(have.a), 6)))
    gap = iv.log((rJ1 - I("1e-100")) / rJ) - 2 * e_fn(rJ - 1)
    eta2 = yJ1 * rJ * gap
    print("   J=%d: r_J = %s, y_{J+1} = %s, eta >= %s" % (J, s_(rJ, 10), mp.nstr(mpf(yJ1.a), 8),
                                                         mp.nstr(mpf(eta2.a), 8)))

# ---------------------------------------------------------------- the best exponent this table allows
print("== margin(beta) - errors on a grid of beta (information) ==")
for bb in ("1.3", "1.8", "2.0", "2.05", "2.1", "2.15", "2.2"):
    b = I(bb)
    G_ = lambda t, b=b: A * pw(tmin, b - BETA) * pw(t, -b)
    e_ = errors(tmin, b, rho, cc, G_)
    m_ = margin(TAB, b)
    eta_b = A * pw(r0, -I("0.3")) * iv.exp(-H) * (H - eu) * (
        1 / (iv.exp(I("0.3") * H) - 1) - 1 / (iv.exp((b - 1) * H) - 1))
    print("   beta'=%s  margin=%s  errors=%s  eta>=%s" % (bb, mp.nstr(mpf(m_.a), 6),
          mp.nstr(mpf((e_["mid"] + e_["sh"] + e_["b"]).b), 6), mp.nstr(mpf(eta_b.a), 6)))

# ---------------------------------------------------------------- sanity grid (not a proof)
print("== sanity grid of the relative errors in t (monotone decrease; not used as proof) ==")
for tt in ("3e4", "1e5", "1e6", "1e8", "1e12"):
    e_ = errors(I(tt), BP, rho, cc, Gtail)
    print("   t=%s  theta=%s  mid=%s  sh=%s" % (tt, mp.nstr(mpf(e_["theta"].b), 5),
          mp.nstr(mpf(e_["mid"].b), 5), mp.nstr(mpf(e_["sh"].b), 5)))

print("\n%d failed" % nfail)
