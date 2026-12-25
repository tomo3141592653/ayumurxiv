"""Numerical tests of the lemmas (floating point; checks for slips, not part of the proof). About half a minute.
usage: python check_lemmas.py            (reads classes/n3.txt ... classes/n6.txt)"""
import math, random
from fractions import Fraction as Fr
import numpy as np
from recheck import fpoly, flip, P_and_a, Chk
rng = np.random.default_rng(20261226); random.seed(20261226)
S, EPS = 1.5, 1e-3; YS = 1 + S

def f(c, z):                                   # multilinear f_L at a complex point
    v = np.array(c, dtype=complex)
    for j in range(len(z) - 1, -1, -1):
        h = 1 << j; v = v[:h] + z[j] * v[h:]
    return v[0]
def m(a, u):
    r = YS - u; x = -1.0
    if 2 * a < 1 and r > 2 * a * YS: x = -(2*a*YS*YS + r*r) / ((1 + 2*a) * YS * r)
    return (YS + r*x) * (YS*YS + r*r + 2*YS*r*x) ** (a - .5) / u ** (2*a)

# 1. closed form of m(a)
w = 0
for _ in range(2000):
    a, u = rng.uniform(0, 1), rng.uniform(.05, YS - .05); r = YS - u; x = np.linspace(-1, 1, 20001)
    g = ((YS + r*x) * (YS*YS + r*r + 2*YS*r*x) ** (a - .5) / u ** (2*a)).min()
    w = max(w, abs(g / m(a, u) - 1)); assert m(a, u) >= math.sqrt(1 - r*r/YS/YS) - 1e-12
print(f"m(a): largest relative difference from a grid minimum {w:.1e}")

# 2. Lemma 4.1/4.2 and Lemma 5.1 on random lattices of the list, random frames, random points
ck = Chk(6, Fr(3, 2), Fr(1, 1000)); rN = rC = rS = 1e9; nS = 0
for n in (3, 4, 5, 6):
    rows = [list(map(int, l.split())) for l in open(f"classes/n{n}.txt")]
    ck = Chk(n, Fr(3, 2), Fr(1, 1000)); short = [r for r in rows if r[1] <= n*n + 9]
    for t in range(250):
        r = random.choice(short if t % 2 else rows); k, H = r[:2]; T = [r[2+n*i:2+n*i+n] for i in range(n)]
        c = flip(fpoly(n, k, T), n, random.randrange(1 << n)); U = [random.randint(600, 1400) for _ in range(n)]
        P, a = P_and_a(c, n, U, 1000); P = float(P); a = [float(x) for x in a]; u = np.array(U) / 1000
        dec = ck.decomp(c)
        if dec and any(l not in ((1, 0), (0, 1)) for l in dec[0]): dec = None
        for _ in range(40):
            v = u; y = rng.uniform(.05, 4, n) + 1j * rng.normal(size=n) * 2
            val = abs(f(c, 1j*y) * f(c, -1j*y))
            low = P * np.prod(y.real / v * (abs(y) / v) ** (2*np.array(a) - 1)); rN = min(rN, val / low)
            th = rng.uniform(-math.pi, math.pi, n) if _ % 2 else math.pi + rng.normal(size=n) * .5
            y = YS + (YS - u) * np.exp(1j * th); val = abs(f(c, 1j*y) * f(c, -1j*y))
            rC = min(rC, val / (P * np.prod([m(a[j], u[j]) for j in range(n)])))
            if dec: rS = min(rS, math.sqrt(val) / math.exp(float(ck.logF(dec, U).a))); 
        nS += bool(dec)
print(f"|P_L(y)| / bound, smallest value:  Lemma 4.2 {rN:.6f};  on polycircles {rC:.6f};  Lemma 5.1 (square roots, {nS} lattices) {rS:.6f}")

# 3. contour representation for the term P_L = (y1+y2)^2:  J = int g1 g2 e^{-2t} t^{c-1} dt / Gamma(c)
c, eps = 12, .2; k, k1 = math.ceil((.5 - eps)*S*c), math.ceil((.5 + eps)*S*c)
t = np.linspace(1e-6, 60, 400001); dt = t[1] - t[0]
logp = lambda i: -S*t + i*np.log(S*t) - math.lgamma(i + 1)
h = sum(np.exp(logp(i)) for i in range(k)); om = sum(np.exp(logp(i)) for i in range(k, k1)); win = dict(h=h, w=om, k=1 - h - om)
def ker(ty, y):
    q = -S / (y - YS); return {'h': 1 - q**k, 'w': q**k - q**k1, 'k': q**k1}[ty] / (y - 1)
def J(ty, r):
    N = 800; th = 2*np.pi*(np.arange(N) + .5) / N; Y = [YS + x*np.exp(1j*th) for x in r]
    W = [ker(a, y) * (y - YS) / N for a, y in zip(ty, Y)]          # dy/(2 pi i) = (y-y*) dtheta/(2 pi)
    return (W[0][:, None] * W[1][None, :] * (Y[0][:, None] + Y[1][None, :]) ** (-c)).sum().real
for ty, radii in (("ww", [(1, 1), (.6, 1.9), (2.2, 1.2)]), ("hh", [(1, 1), (.7, 2.1)]), ("kk", [(1.7, 1.7), (1.6, 2.2), (1.2, 1.2)]), ("hk", [(1, 1.8), (2, 2), (1, 1.2)])):
    d = (win[ty[0]] * win[ty[1]] * np.exp(-2*t + (c - 1)*np.log(t) - math.lgamma(c))).sum() * dt
    print(f"J({ty}) direct {d:.9e}", *[f"r={r}: {J(ty, r):.9e}" for r in radii])
print("   (for the piece k the representation needs r > s = 1.5; the last radius in the lines kk and hk violates this)")

# 4. sum-zero type: gain of the wall max_u [(n-1) log u - n w_s(u)] against (n/2) log 2 - log n; both frames of the variance
def gain(n, s, eps):
    u = np.linspace(1, min(1 + s, 3) - 1e-6, 2000001)
    return ((n-1)*np.log(u) - n*(.5+eps)*s*np.log(s/(1+s-u))).max() if s < 1e6 else ((n-1)*np.log(u) - n*(.5+eps)*(u-1)).max()
for n, s, e in ((6, 1, 0), (6, 1.5, 0), (6, 1.5, 1e-3), (6, 1.5, 1e-2), (7, 1.5, 0), (7, 3, 0), (7, 3, 1e-3), (11, 1e9, 0), (12, 1e9, 0)):
    print(f"n={n} s={'inf' if s > 1e6 else s} eps={e}: gain {gain(n, s, e):.5f}, needed {n/2*math.log(2) - math.log(n):.5f}")
