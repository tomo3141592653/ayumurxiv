"""Second implementation of the main numbers. Shares no code with the other scripts.

 1. disk with a dent and a bump, order lambda (Section 2, examples (a) and (b)).
    The gauge part is computed from the correlator of two field strengths, as the area integral
    of 8/r^4 over bump x dent, and the scalar part from arc length elements. The other script
    uses line integrals for both.
 2. lambda = 0: the sum rules (S1), (S3) with exact rational block coefficients and with A_K, A_l
    from termwise integration, and the size of the truncation error as a function of the cutoff.
 3. a test of (S1), (S3) with dimensions that are not integers. E(z) = (1-z)^s - z^s satisfies
    E(1-z) = -E(z), so z^2 E(z) solves the crossing equation. Its blocks have dimensions
    2, 3, 4, ... and 1+s, 2+s, ...; for 0 < s < 1 the lowest one lies between 1 and 2 and needs
    the finite part. The sum rules are linear in f, so they must hold for z^2 E(z) without the
    term chi (coefficients need not be positive here). The contour argument for (S3) needs
    g = o(|w|^2) at infinity, that for (S1) needs g -> 0, that is s < 0. For -1 < s < 0 the
    lowest dimension is below 1 and the integrals are analytically continued in the dimension.
"""
from fractions import Fraction as F
import numpy as np

PI = np.pi


# ---------- 1. weak coupling
def disk(beta=0.5, h=0.25, n=60):
    x, w = np.polynomial.legendre.leggauss(n)
    phi, wphi = beta * x, beta * w
    p = h * np.cos(PI * phi / (2 * beta)) ** 4
    dp = -4 * h * (PI / (2 * beta)) * np.cos(PI * phi / (2 * beta)) ** 3 * np.sin(PI * phi / (2 * beta))

    def area(sign):
        # points and weights of the region between r = 1 and r = 1 + sign*p
        u, wu = (x + 1) / 2, w / 2
        r = 1 + sign * np.outer(p, u)
        return r, np.outer(wphi * p, wu) * r

    ra, wa = area(+1)
    rb, wb = area(-1)
    ca, sa, cb, sb = np.cos(phi), np.sin(phi), np.cos(phi + PI), np.sin(phi + PI)
    XA, YA = (ra * ca[:, None]).ravel(), (ra * sa[:, None]).ravel()
    XB, YB = (rb * cb[:, None]).ravel(), (rb * sb[:, None]).ravel()
    gauge = 0.0
    for X, Y, W in zip(XA, YA, wa.ravel()):
        gauge += 8 * W * np.sum(wb.ravel() / ((X - XB) ** 2 + (Y - YB) ** 2) ** 2)

    def arc(sign, shift):
        r = 1 + sign * p
        return r * np.cos(phi + shift), r * np.sin(phi + shift), wphi * np.hypot(r, sign * dp)

    def S(c1, c2):
        return 2 * np.sum(np.outer(c1[2], c2[2]) / (np.subtract.outer(c1[0], c2[0]) ** 2 + np.subtract.outer(c1[1], c2[1]) ** 2))

    # A has bump and dent, B neither, A|B the bump only, A&B the dent only
    b1, b0, d1, d0 = arc(1, 0), arc(0, 0), arc(-1, PI), arc(0, PI)
    scalar = S(b1, d0) + S(b0, d1) - S(b1, d1) - S(b0, d0)
    return scalar, gauge


def line(T, h=0.5, n=60):
    """example (a): dent at 0 and bump at T on the half-plane y < 0, profile h cos^4(pi s/2)"""
    x, w = np.polynomial.legendre.leggauss(n)
    p, dp = h * np.cos(PI * x / 2) ** 4, -2 * PI * h * np.cos(PI * x / 2) ** 3 * np.sin(PI * x / 2)
    u, wu = (x + 1) / 2, w / 2
    W, Y = np.outer(w * p, wu).ravel(), np.outer(p, u).ravel()
    X = np.repeat(x, n)
    gauge = sum(8 * a * np.sum(W / ((T + X - b) ** 2 + (Y + c) ** 2) ** 2) for a, b, c in zip(W, X, Y))
    arc = lambda s, c: (x + c, s * p, w * np.hypot(1, s * dp))
    S = lambda a, b: 2 * np.sum(np.outer(a[2], b[2]) / (np.subtract.outer(a[0], b[0]) ** 2 + np.subtract.outer(a[1], b[1]) ** 2))
    b1, b0, d1, d0 = arc(1, T), arc(0, T), arc(-1, 0), arc(0, 0)
    return S(b1, d0) + S(b0, d1) - S(b1, d1) - S(b0, d0) + gauge


# ---------- 2, 3. sum rules
def series(D, M=20000):
    """coefficients c_m of 2F1(D+1, D+2; 2D+4; z)"""
    m = np.arange(M - 1)
    return np.concatenate([[1.0], np.cumprod((D + 1 + m) * (D + 2 + m) / ((2 * D + 4 + m) * (m + 1.0)))])


def integrals(D, M=20000):
    """(int l z^-2 k_D, FP int K z^-2 k_D) by termwise integration; powers z^s with s = D-1+m"""
    c, s = series(D, M), D - 1 + np.arange(M)
    # moment of K: partial fractions, combined for large s to avoid cancellation
    with np.errstate(divide="ignore", invalid="ignore"):
        mom = 1 / (s - 1) - 1 / s + 1 / (s + 2) - 1 / (s + 3) - 2 / (s + 1) ** 2
    big = s > 300
    t = s[big] + 1
    mom[big] = 14 / t**4 - 20 / t**5
    return np.sum(c / (s + 1) ** 2), np.sum(c * mom)


def A(D):
    il, ik = integrals(float(D))
    pre = 2 * np.sin(PI * float(D) / 2) ** 2 / (float(D) - 1)
    return pre * il, pre * ik


def blocks(coef, dims):
    """coef: dict power -> Fraction of a power series in z; removes z^(D+1) 2F1 for D in dims in order"""
    out, top = {}, max(coef)
    for D in dims:
        b = coef.get(D + 1, F(0))
        out[D] = b
        c, m = b, 0
        while D + 1 + m <= top:
            coef[D + 1 + m] = coef.get(D + 1 + m, F(0)) - c
            c = c * (D + 1 + m) * (D + 2 + m) / ((2 * D + 4 + m) * (m + 1))
            m += 1
    return out


def subtract_B2(coef, C2):
    """subtract C2 * (z - z 2F1(1,2;4;z))"""
    top, c, m = max(coef), F(1), 0
    coef[F(1)] = coef.get(F(1), F(0)) - C2
    while 1 + m <= top:
        coef[F(1 + m)] = coef.get(F(1 + m), F(0)) + C2 * c
        c = c * (1 + m) * (2 + m) / ((4 + m) * F(m + 1))
        m += 1


def lambda0(top=62):
    # z(2z-1)/(z-1) = z - z^2 - z^3 - ...
    coef = {F(1): F(1)}
    coef.update({F(i): F(-1) for i in range(2, top + 1)})
    coef[F(1)] -= 1
    subtract_B2(coef, F(1))
    b = blocks(coef, [F(D) for D in range(1, top)])
    # a_D = b_D (1-D); D -> 1: a_D A(D) -> -2 b_1 * integral
    # the moment has cancelling poles at s = 0 and s = 1; take the limit by linear extrapolation
    p, q = integrals(1 + 1e-4), integrals(1 + 2e-4)
    il2, ik2 = 2 * p[0] - q[0], 2 * p[1] - q[1]
    Sl, SK = -2 * float(b[F(1)]) * il2, -2 * float(b[F(1)]) * ik2
    rows = []
    for D in range(3, top, 2):
        al, ak = A(D)
        Sl += float(b[F(D)]) * (1 - D) * al
        SK += float(b[F(D)]) * (1 - D) * ak
        rows.append((D, 6 / PI**2 * Sl, 3 / PI**2 * SK))
    return [float(b[F(D)] * (1 - D)) for D in range(2, 6)], rows


def powers(s, top=40):
    """block data of z^2 [(1-z)^s - z^s]; s a Fraction, not an integer"""
    c, coef = F(1), {}
    for n in range(top):
        coef[F(n + 2)] = c
        c = c * (s - n) / (n + 1) * -1
    C2 = F(-2)  # F_B2 = -z^2/2 + ...
    coef[F(1)] = F(0)
    subtract_B2(coef, C2)
    assert coef[F(1)] == 0 and coef[F(2)] == 0
    b1 = blocks(coef, [F(n) for n in range(2, top)])
    frac = {2 + s + n: F(-1) if n == 0 else F(0) for n in range(top)}
    b2 = blocks(frac, [1 + s + n for n in range(top - 1)])
    Sl = SK = 0.0
    rows = []
    for D, b in sorted({**b1, **b2}.items()):
        if D.denominator == 1 and D % 2 == 0:
            continue
        al, ak = A(D)
        a = float(b * (1 - D))
        Sl, SK = Sl + a * al, SK + a * ak
        rows.append((float(D), a, Sl, SK))
    return float(C2), rows


if __name__ == "__main__":
    print("1. disk, half-width 0.5, h = 0.25, in units of lambda/16 pi^2")
    for n in (24, 48):
        s, g = disk(n=n)
        print(f"   n={n}: scalar {s:.7e}  gauge {g:.7e}  total {s+g:.7e}")
    print("   paper: scalar -1.0412e-2, gauge +4.466e-3, total -5.945806e-3")
    print("   half-plane, T = 3, 4, 6, 12, 100:", ["%.4e" % line(T) for T in (3, 4, 6, 12, 100)])
    print("   paper: +3.8e-3, -5.4e-3, -4.6e-3, -1.44e-3, -2.210e-5")
    print("   A_K, A_l at 1.2, 1.5, 1.8, 2.5, 3, 3.5:", ["%.4g, %.4g" % A(D)[::-1] for D in (1.2, 1.5, 1.8, 2.5, 3, 3.5)])
    a, rows = lambda0()
    print("2. lambda = 0; a_2..a_5 =", a)
    for D, sl, sk in rows:
        if D in (3, 5, 7, 11, 21, 31, 61):
            print(f"   Delta <= {D:2d}: (S1)/(pi^2/6) = {sl:.7f}   (S3) = {sk:.10f}   error of (S3) = {sk+1:.2e}")
    print("3. dimensions that are not integers; C^2 = -2")
    print(f"   expected: sum a A_l = {PI**2/3:.9f} (s < 0 only),  sum a A_K = {-2*PI**2/3:.9f}")
    for s in (F(1, 2), F(1, 3), F(3, 4), F(-1, 2), F(-3, 4)):
        C2, rows = powers(s)
        print(f"   s = {s}: lowest dimension {rows[0][0]:.4f}, a = {rows[0][1]:+.4f}")
        for m in (4, 10, 20, len(rows)):
            D, a, sl, sk = rows[m - 1]
            print(f"      Delta <= {D:7.3f}: sum a A_l = {sl:.9f}   sum a A_K = {sk:.9f}")
