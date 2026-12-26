"""Numerical tests for Section 3-4 (not part of the proof).
1. Theorem 3.1 on random Hermitian H, B (complex) and on real symmetric H with real diagonal B.
2. Corollary 3.2 on lattices from the lists: |P_L(y)| >= H^2 prod (1+sigma_j^2/4)^(-1/2) for Re y_j >= 1.
3. g(t) <= 0 for s = 399/100, eps = 1/1000, and F <= 1 on the four sides of the rectangle used in the proof.
4. J_L on circles and on the rectangle agree (P_L = (y1+y2)^2, c = 12, eps = 0.2, s = 399/100). Radii with s/r much
   larger than 1 are not used: there the double sum cancels by many orders of magnitude and double precision fails.
usage: python check_rect.py classes_n8.txt"""
import sys, math, itertools
import numpy as np
rng = np.random.default_rng(20261226)

def herm(n, real=False):
    A = rng.normal(size=(n, n)) + (0 if real else 1j * rng.normal(size=(n, n)))
    return (A + A.conj().T) / 2 * rng.uniform(.2, 5)

def test1():
    worst = np.inf
    for n in (1, 2, 3, 5, 8):
        for t in range(4000):
            real = t % 2 == 0
            H = herm(n, real); B = np.diag(rng.normal(size=n) * rng.uniform(.1, 6)) if real else herm(n)
            I = np.eye(n)
            lhs = abs(np.linalg.det(H + 1j * I + B)) * abs(np.linalg.det(H + 1j * I - B))
            rhs = abs(np.linalg.det(H + 1j * I))**2 / math.sqrt(np.linalg.det(I + B @ B / 4).real)
            worst = min(worst, lhs / rhs)
    print(f"1. Theorem 3.1: min lhs/rhs over 20000 random pairs = {worst:.12f}")
    H, B = np.array([[2.]]), np.array([[1.]])
    print("   equality example h=2,b=1:", abs(3 + 1j) * abs(1 + 1j), 5 / math.sqrt(1.25))

def fpoly_eval(k, T, z):
    n = len(T); S = np.array(T, float) / k
    return np.linalg.det(S + np.diag(z)) * k  # det(D + C Z) with (C D) = k (I S), up to the factor k^(n-1)

def test2(fn):
    rows = [list(map(int, l.split())) for l in open(fn)]
    n = math.isqrt(len(rows[0]) - 2); worst = np.inf
    for r in rows:
        k, H2 = r[:2]; T = np.array(r[2:], float).reshape(n, n)
        for phi in rng.integers(0, 2**n, size=4):
            for _ in range(25):
                yr = 1 + rng.exponential(.7, size=n); sg = rng.normal(size=n) * rng.uniform(0, 8)
                # P_L(y) = f(iy) f(-iy); frames: z_j -> -1/z_j on the flipped tori multiplies f by z_j (up to sign)
                def f(z):
                    zz = np.array([(-1 / z[j]) if (phi >> j) & 1 else z[j] for j in range(n)])
                    pre = np.prod([z[j] for j in range(n) if (phi >> j) & 1]) if phi else 1
                    return pre * np.linalg.det(T / k + np.diag(zz)) * k
                y = yr + 1j * sg
                P = f(1j * y) * f(-1j * y)
                Pv = (f(1j * np.ones(n)) * f(-1j * np.ones(n))).real
                bound = Pv * np.prod((1 + sg**2 / 4)**-.5)
                worst = min(worst, abs(P) / bound)
        assert abs(Pv - H2) < 1e-6 * H2 or phi, (Pv, H2)
    print(f"2. Corollary 3.2 on {len(rows)} classes x 4 frames x 25 points: min |P_L(y)| / bound = {worst:.6f}")

def test3():
    s, eps = 3.99, 1e-3; al = .5 - eps
    t = np.linspace(0, 1e4, 2_000_001)
    g = .25 * np.log1p(t / 4) - al * s / 2 * np.log1p(t / s**2)
    print(f"3. max g(t) on [0,1e4] = {g.max():.3e} (at t = {t[g.argmax()]}),  1/(2 alpha) = {1/(2*al):.5f}, 8 alpha = {8*al}")
    T = s
    while (s / T)**(al * s) * (1 + T * T / 4)**.25 > 1: T += .01
    R = 1 + 2 * s
    def F(y): q = s / abs(y - (1 + s)); return q**(al * s) * (1 + y.imag**2 / 4)**.25
    sides = [1 + 1j * np.linspace(-T, T, 20001), R + 1j * np.linspace(-T, T, 20001),
             np.linspace(1, R, 20001) + 1j * T, np.linspace(1, R, 20001) - 1j * T]
    print(f"   T = {T:.2f}, R = {R}; max F on the four sides:", [f"{max(F(y) for y in side):.6f}" for side in sides])

def test4():
    s, eps, c = 3.99, .2, 12; ys = 1 + s; al, be = .5 - eps, .5 + eps
    km, kp = math.ceil(al * s * c), math.ceil(be * s * c)
    rho = lambda y: sum((-s)**N / (y - ys)**(N + 1) for N in range(km, kp))
    P = lambda y1, y2: (y1 + y2)**2
    def circle(r, m=400):
        th = 2 * np.pi * (np.arange(m) + .5) / m; y = ys + r * np.exp(1j * th); dy = 1j * r * np.exp(1j * th) * 2 * np.pi / m
        return y, dy
    def rect(Rr, Tt, m=1600):
        pts = [1 - 1j * Tt, Rr - 1j * Tt, Rr + 1j * Tt, 1 + 1j * Tt, 1 - 1j * Tt]; Y, D = [], []
        for a, b in zip(pts, pts[1:]):
            u = (np.arange(m) + .5) / m
            # Gauss-Legendre per side for accuracy
            x, w = np.polynomial.legendre.leggauss(200)
            Y.append(a + (b - a) * (x + 1) / 2); D.append((b - a) / 2 * w)
        return np.concatenate(Y), np.concatenate(D)
    def J(c1, c2):
        y1, d1 = c1; y2, d2 = c2
        r1 = np.array([rho(y) for y in y1]) * d1; r2 = np.array([rho(y) for y in y2]) * d2
        M = P(y1[:, None], y2[None, :])**(-c / 2)
        return (r1 @ M @ r2) / (2j * np.pi)**2
    print("4. J_L for P=(y1+y2)^2, c=12, eps=0.2:  circle r=s:", J(circle(s), circle(s)).real,
          " circle r=3.5:", J(circle(3.5), circle(3.5)).real, " circle r=4.5:", J(circle(4.5), circle(4.5)).real, " rectangle [1,1+2s]x[-6,6]:", J(rect(1 + 2 * s, 6), rect(1 + 2 * s, 6)).real)
    # exact: J = int_0^inf omega(t)^2 e^{-2t} t^{c-1} dt / Gamma(c) with omega the window (as in the paper, Section 6.5)
    from scipy.stats import poisson; from scipy.integrate import quad
    om = lambda t: poisson.cdf(kp - 1, s * t) - poisson.cdf(km - 1, s * t)
    val = quad(lambda t: om(t)**2 * math.exp(-2 * t) * t**(c - 1) / math.gamma(c), 0, 80, limit=400)[0]
    print("   exact integral:", val)

test1(); test2(sys.argv[1]); test3(); test4()
