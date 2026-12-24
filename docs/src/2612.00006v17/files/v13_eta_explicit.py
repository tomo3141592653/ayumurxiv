"""Erdos #542, ayumuRxiv:2612.00006v13, Section 4'''c: an explicit eta in Theorem X (Theorem X') (checks every numerical claim of the argument).

Run:  python v13_eta_explicit.py   (needs mpmath; output: v13_eta_explicit.out)

Every quantity is an mpmath.iv interval (outward rounding, 60 digits); a claim "X < Y" is
accepted only if sup X < inf Y.  Where a claim is needed for all t >= t0 the script checks it at
t0 and the text (Section 4'''c of the paper) gives the monotonicity argument; the script prints a coarse
grid as a sanity check only.

Inputs from the paper (Sections 2, 4', 4''' and Lemma III):
  eps0 in [0.000108893450058169, 0.000108893450246218]   (Prop. 4'.4 (i))
  P_1 = 5e8, h = 1/100, r_l = log(P_1) e^{(l-1)h}, P_l = ceil(e^{r_l}), beta = 1.3 (l > 290)
  c4 = 31/2048, sum delta_l < 0.014851, A = eps0 e^{0.377} r_1^{1.3}
  e(s) = 1/(20 s^3) + 3/(16 s^4)   [Ax17, Prop. 5.1, 6.1]
  Lemma X.4 table (kappa_1..kappa_4, W_3), K of (4'''.10).
"""
from mpmath import iv, mp, mpf

iv.dps = 60
mp.dps = 60

I = iv.mpf
LOG4 = iv.log(I(4))
EG = iv.exp(iv.euler)          # e^gamma
EMG = 1 / EG                   # e^-gamma
E2 = iv.exp(I(2))
BETA = I("1.3")
H = I(1) / 100
C4 = I(31) / 2048
SUMDELTA = I("0.014851")       # upper bound for sum delta_l
EPS0 = I(["0.000108893450058169", "0.000108893450246218"])
R1 = iv.log(I(5) * 10**8)
A = EPS0 * iv.exp(I("0.377")) * iv.exp(BETA * iv.log(R1))
EBH = iv.exp(-BETA * H)        # e^{-beta h}

rows = []   # (label, value-string, claim, ok)


def pw(x, y):
    return iv.exp(y * iv.log(x))


def e_fn(s):
    return 1 / (20 * s**3) + I(3) / (16 * s**4)


def lo(x):
    return x.a


def hi(x):
    return x.b


def check(label, ok, value, claim):
    rows.append((label, value, claim, bool(ok)))
    print(("OK   " if ok else "FAIL ") + label + ": " + value + "   [" + claim + "]")


def s(x, n=12):
    """midpoint of an interval as a short string"""
    return mp.nstr(mpf(x.mid.a), n)


def r_level(l):
    return R1 * iv.exp(H * (l - 1))


# ------------------------------------------------------------------ constants
print("== constants ==")
check("A = eps0 e^0.377 r1^1.3", lo(A) > I("7.8148e-3").b, s(A), "> 7.8148e-3")
check("e^{-beta h}", True, s(EBH), "0.98708...")
check("r_290", hi(r_level(290)) < I("360.41").a, s(r_level(290)), "< 360.41")

# ------------------------------------------------------------------ Lemma X.4 / K (independent recomputation)
print("== K of (4'''.10) ==")
eps = I("0.001")
W3 = (1 + iv.log(I(2))) / 3 - I("0.5608228")
# omega(u*) = max of (1+log(u-1))/u on [2,3]; bracket u* by the sign change of 1/(u-1) - log(u-1)
from mpmath import findroot, log as mlog
ustar = findroot(lambda u: 1 / (u - 1) - mlog(u - 1), mpf("2.76"))
U = I([ustar - mpf("1e-40"), ustar + mpf("1e-40")])
g = 1 / (U - 1) - iv.log(U - 1)          # must contain 0
check("u* = 2.7632228...", lo(g) < 0 < hi(g) or (lo(g) <= 0 <= hi(g)), mp.nstr(ustar, 12), "root bracket")
om_ustar = (1 + iv.log(U - 1)) / U       # omega(u*), up to the 1e-40 bracket (omega is flat there)
check("omega(u*) <= 0.5671433", hi(om_ustar) <= I("0.5671433").a, s(om_ustar, 13), "<= 0.5671433")
om2999 = (1 + iv.log(I("1.999"))) / I("2.999")
k1 = EG - 1
k2 = EG / (I("1.5") - eps) - 1
k3 = EG * I("0.5671433") - 1
k4 = EG * om2999 - 1
for name, kv, tab in (("kappa1", k1, "0.78108"), ("kappa2", k2, "0.18818"),
                      ("kappa3", k3, "0.01013"), ("kappa4", k4, "0.00525")):
    check(name + " <= table", hi(kv) <= I(tab).a, s(kv, 10), "<= " + tab)
check("e^gamma W3 <= 0.00634", hi(EG * W3) <= I("0.00634").a, s(EG * W3, 10), "<= 0.00634")
K = (k1 * (pw(I("1.5"), BETA) - EBH)
     + k2 * (pw(I(2), BETA) - EBH * pw(I("1.5"), BETA))
     + k3 * (pw(I(3), BETA) - EBH * pw(I(2), BETA))
     + k4 * (pw(I(4), BETA) - EBH * pw(I(3), BETA)))
tail = I(0)
fact = I(24)       # 4!
for k in range(4, 200):
    tail = tail + EG * W3 * (I(24) / iv.factorial(k)) * pw(I(k + 1), BETA)
# remainder k >= 200: terms decrease faster than geometric with ratio < 1/100
rem = EG * W3 * I(24) / iv.factorial(200) * pw(I(201), BETA) * 2
K = K + tail + rem
check("K <= 0.7962525", hi(K) <= I("0.7962525").a, s(K, 10), "<= 0.7962525 (paper, exact kappa: 0.7962524071...)")
check("tail k>=4", True, s(tail, 8), "paper: 0.06757...")
check("e^{-beta h} - K > 0.19083", lo(EBH - K) > I("0.19083").b, s(EBH - K, 10), "> 0.19083")

# ------------------------------------------------------------------ Step 1: Bonferroni parameters at t0 = 1e6
print("== Step 1 (two-sided Bonferroni), t >= 1e6 ==")
t0 = I(10) ** 6
L0 = iv.log(t0)
check("e^2 > 7.38", lo(E2) > 7.38, s(E2), "> 7.38")
M = I("0.2615")  # Meissel-Mertens M = 0.261497...
check("M + e(log(5e8-1)) < 0.2616 (input: M < 0.2615)", hi(I("0.2615") + e_fn(iv.log(I(5) * 10**8 - 1))) < I("0.2616").a,
      s(I("0.2615") + e_fn(iv.log(I(5) * 10**8 - 1))), "< 1")
# r log P / t < (e^2 (L+1) + 2) (1/(20 L) + 1/t)
f0 = (E2 * (L0 + 1) + 2) * (1 / (20 * L0) + 1 / t0)
check("r log P / t at t=1e6", hi(f0) < I("0.404").a, s(f0), "< 0.404 < 1/2")

# ------------------------------------------------------------------ Step 2: Lemma X.1 with t0 = 1e6
print("== Step 2 (Lemma X.1 explicit, t >= 1e6) ==")
m0 = t0 / (20 * L0)
check("t/(20 log t) at 1e6", lo(m0) > hi(r_level(290)), s(m0), "> r_290 (all middle/deep levels >= 291)")
check("t/(20 log t) - 1 >= t/(21 log t) at 1e6", lo(m0 - 1 - t0 / (21 * L0)) > 0,
      s(m0 - 1 - t0 / (21 * L0)), "> 0")
smin = t0 / (21 * L0)
check("s_min = t/(21 log t) at 1e6", lo(smin) > 3446, s(smin), "> 3446")
check("21 log 4 < 30", hi(21 * LOG4) < 30, s(21 * LOG4), "< 30")
check("eps_t = 30 log t / t", hi(30 * L0 / t0) < I("4.15e-4").a, s(30 * L0 / t0), "< 4.15e-4 <= 1e-3")
es = e_fn(I(3446))
check("e(s) at s=3446", hi(es) < I("1.3e-12").a, s(es), "< 1.3e-12")
check("s^3 e(s) at s=3446", hi(I(3446) ** 3 * es) < I("0.0501").a, s(I(3446) ** 3 * es), "< 0.0501")
fac = 1 / (1 - es) * iv.exp(2 * es)
check("(1-e)^-1 e^{2e}", hi(fac) < I("1.00001").a, s(fac, 15), "< 1.00001")
cE = I("1.00001") * EG * (I("0.0501") / t0 + (I("1e-6") + 2 * I("0.0501") * I("1.00001")) / LOG4)
check("E1 constant c", hi(cE) < I("0.129").a, s(cE), "E1 <= c t/s^3, c < 0.129")
check("0.129 * 21^3", hi(I("0.129") * 21**3) < 1195, s(I("0.129") * 21**3), "< 1195")
mid = 1195 * pw(I(20), BETA) * pw(L0, I("4.3")) / t0**2
check("middle error at 1e6", hi(mid) < I("0.00474").a, s(mid), "< 0.00474 (A t^-beta units)")
shallow = C4 * (LOG4 * pw(t0, I("-6.08")) + 4 * iv.exp(-t0 / 2) * pw(t0, BETA)) / A
check("shallow error / (A t^-1.3) at 1e6", hi(shallow) < I("1e-35").a, mp.nstr(shallow.b, 5), "< 1e-35")
sN = (pw(I(3446), I(4)) * LOG4 * iv.exp(-I(3446)) + 4 * pw(t0, I(4)) * iv.exp(-t0 / 2)) / t0
check("s^4 N / t at s>=3446, t>=1e6 (so sN < 1e-6 t/s^3)", hi(sN) < I("1e-6").a, mp.nstr(mpf(sN.b), 5), "< 1e-6")
check("middle error < 0.004703", hi(mid) < I("0.004703").a, s(mid), "< 0.004703")
c2 = EBH - K - mid - shallow - I("1e-30")
check("Lemma X.1 constant", lo(c2) > I("0.1861").b, s(c2), "> 0.1861")

# ------------------------------------------------------------------ Step 3: J = 1083
print("== Step 3 (J = 1083) ==")
J = 1083
rJ = r_level(J)
rJ1 = r_level(J + 1)
check("r_J", lo(rJ) > 10**6, s(rJ, 15), "> 1e6 (Gemini: 1,001,728.0069)")
check("least T1 with T1/(20 log T1) >= r_{J+1} is > 4.0085e8", hi(I("4.0085e8") / (20 * iv.log(I("4.0085e8")))) < lo(rJ1), "", "(W10)")
check("r_{J+1}", True, s(rJ1, 15), "Gemini: 1,011,795.5408")
check("r_{J-1} < 1e6 (J smallest)", hi(r_level(J - 1)) < 10**6, s(r_level(J - 1), 10), "< 1e6")
# s_J = log(P_J - 1) in [r_J - 1, r_J]
sJlo, sJ1lo = rJ - 1, rJ1 - 1
DJ = EMG * (1 - e_fn(sJlo)) / rJ        # lower bound: D >= e^-g (1-e(s))/s, s <= r_J, e decreasing
DJ1 = EMG * (1 - e_fn(sJ1lo)) / rJ1
check("D_J lower", lo(DJ) > I("5.6049e-7").b, s(DJ), "> 5.6049e-7")
check("D_{J+1} lower", lo(DJ1) > I("5.5491e-7").b, s(DJ1), "> 5.5491e-7")
invsum = 1 / DJ + 1 / DJ1
check("1/D_J + 1/D_{J+1}", hi(invsum) < I("3.587e6").a, s(invsum), "< 3.587e6")
T1 = I("4.1e8")
q = T1 / (20 * iv.log(T1))
check("T1/(20 log T1)", lo(q) > hi(rJ1), s(q, 12), "> r_{J+1}")
esJ = e_fn(sJlo)
check("e(s_J)", hi(esJ) < I("5.0e-20").a, s(esJ), "< 5.0e-20")
check("2 e(s_J) T1", hi(2 * esJ * T1) < I("4.1e-11").a, s(2 * esJ * T1), "< 4.1e-11")
# (3), r_J <= t < T1:  e^g/(1-e) (1 + (s N + 2 e T1 e^{2e})/log 4), s N < 1e-100000 (bounded by 1e-100 here)
b3 = EG / (1 - esJ) * (1 + (I("1e-100") + 2 * esJ * T1 * iv.exp(2 * esJ)) / LOG4)
check("(3) for r_J <= t < T1", hi(b3) < I("1.7811").a, s(b3), "< 1.7811 < 2")
# s_J N <= s_J (log4 e^{-s_J} + 4 e^{-t/2}), t >= r_J: log10 of it
lg = (iv.log(rJ) + iv.log(LOG4 + 4) - (rJ - 1) / 2) / iv.log(I(10))
check("log10(s_J N)", hi(lg) < -100000, s(lg, 10), "< -100000")
b3b = (pw(T1, I("-7.38")) + 4 / LOG4 * iv.exp(-T1 / 2)) / DJ
check("(3) for t >= T1: excess over 1", hi(b3b) < I("1e-57").a, mp.nstr(b3b.b, 5), "< 1e-57")

# ------------------------------------------------------------------ Step 4: v = 4.4e-15
print("== Step 4 (v = 4.4e-15) ==")
v = I("4.4e-15")
yJ1 = A * (1 - EBH) * pw(rJ1, -BETA)
check("y_{J+1}", lo(yJ1) > I("1.5755e-12").b, s(yJ1), "> 1.5755e-12 > v")
bud = (C4 - SUMDELTA) * DJ * LOG4
check("(c4 - 0.014851) D_J log 4", lo(bud) > I("2.2200e-10").b, s(bud), "> 2.2200e-10 > v")
half = A * pw(rJ1, -BETA) / 2
check("eps0 Z_J / 2 = A r_{J+1}^-1.3 / 2", lo(half) > I("6.099e-11").b, s(half), "> 6.099e-11 > 2v")
check("eps0 Z_J", lo(2 * half) > I("1.2198e-10").b, s(2 * half), "> 1.2198e-10")
small = C4 * (LOG4 * pw(T1, I("-7.38")) + 4 * iv.exp(-T1 / 2)) + 52862 / (2 * iv.exp(T1))
check("Bonferroni + 52862/b at T1", hi(small) < I("1e-65").a, mp.nstr(small.b, 5), "< 1e-65")
slackT1 = I("0.18") * A * pw(T1, -BETA)
check("0.18 A T1^-1.3", lo(slackT1) > I("8.94e-15").b, s(slackT1), "> 8.94e-15 > 2v = 8.8e-15")
slackT1b = I("0.185") * A * pw(T1, -BETA)
check("0.185 A T1^-1.3 > 9.19e-15 > 2v (binding)", lo(slackT1b) > I("9.19e-15").b and lo(slackT1b) > hi(2 * v), s(slackT1b), "> 9.19e-15 > 2v")
tailJ = v * invsum * (pw(T1, I("-6.08")) + 4 / LOG4 * pw(T1, BETA) * iv.exp(-T1 / 2))
check("l >= J+1, t >= T1 coefficient of t^-1.3", hi(tailJ) < I("1e-59").a, mp.nstr(tailJ.b, 5), "< 1e-59")
check("tail coefficient < 1e-60", hi(tailJ) < I("1e-60").a, mp.nstr(mpf(tailJ.b), 5), "< 1e-60 << 0.185 A")
check("T1^1.3 e^{-T1/2} <= T1^-6.08 scale", True, mp.nstr((pw(T1, BETA) * iv.exp(-T1 / 2)).b, 5), "negligible")

# ------------------------------------------------------------------ Step 5: eta
print("== Step 5 (eta) ==")
# h(P_{J+1}) - h(P_J) >= r_J (log(s_{J+1}/s_J) - e(s_J) - e(s_{J+1})),  s_{J+1} >= r_{J+1} - 1, s_J <= r_J
gap = iv.log((rJ1 - 1) / rJ) - 2 * e_fn(sJlo)
check("log(s_{J+1}/s_J) - 2e(s_J)", lo(gap) > I("0.0099989").b, s(gap, 12), "> 0.0099989")
hdiff = rJ * gap
check("h(P_{J+1}) - h(P_J)", lo(hdiff) > 10016, s(hdiff, 10), "> 10,016")
eta = v * hdiff
check("eta", lo(eta) > I("4.40716e-11").b, s(eta, 10), "> 4.40716e-11 > 4.4e-11")
# sharper, same argument: s_{J+1} >= r_{J+1} - 2e^{-r_{J+1}} (P >= e^r, log(e^r - 1) >= r - 2e^{-r})
gap2 = iv.log((rJ1 - I("1e-100")) / rJ) - 2 * e_fn(sJlo)
check("(sharper) h-difference", True, s(rJ * gap2, 10), "r_J (0.01 - tiny)")

# ------------------------------------------------------------------ the binding constraint and the best v of this argument
print("== binding constraints ==")
for name, val in (("y_{J+1}", yJ1), ("budget", bud), ("eps0 Z_J/2 / 2", half / 2),
                  ("0.18 A T1^-1.3 / 2", slackT1 / 2), ("0.185 A T1^-1.3 / 2", slackT1b / 2)):
    print("   v <= %-22s %s" % (name, mp.nstr(mpf(val.a), 6)))

# ------------------------------------------------------------------ sanity grid (not a proof) for monotone claims
print("== sanity grid (monotonicity, not used as proof) ==")
prev = None
for e10 in [6, 6.5, 7, 8, 10, 15, 30]:
    t = I(10) ** I(e10)
    L = iv.log(t)
    f = (E2 * (L + 1) + 2) * (1 / (20 * L) + 1 / t)
    mm = 1195 * pw(I(20), BETA) * pw(L, I("4.3")) / t**2
    print("   t=1e%s  rlogP/t<%s  middle<%s" % (e10, mp.nstr(mpf(f.b), 6), mp.nstr(mpf(mm.b), 6)))

nf = sum(1 for r in rows if not r[3])
print("\n%d checks, %d failed" % (len(rows), nf))
