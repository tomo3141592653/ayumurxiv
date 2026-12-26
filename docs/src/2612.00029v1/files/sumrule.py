"""Checks of the sum rules of Theorem 1.

  (S1)  (pi^2/6) (2 - C^2) = sum_n a_n A_l(D_n)
  (S3)  C^2 - 2 = (3/pi^2) sum_n a_n A_K(D_n)
  A_k(D) = 2 sin^2(pi D/2)/(D-1) * FP int_0^1 k(z) z^-2 k_D(z) dz,
  k_D(z) = z^(D+1) 2F1(D+1, D+2; 2D+4; z),
  l(z) = -log z,   K(z) = (1-z)(1+z^3)/z^2 + 2 log z.
FP is the finite part (analytic continuation in D) and matters only for D < 2 with the kernel K.

What is checked:
 1. the functional equation Re q(z+i0) = q(z/(z-1)) + q(1/z) on 0<z<1 for q_L, q_R; kernels l, R, K
 2. K > 0 on (0,1); signs and zeros of A_K, A_l; slope A_K'(2) = pi^2/2
 3. the integral by quadrature against termwise integration of the hypergeometric series
 4. generalized free field f = x(2x-1)/(x-1) with C^2 = 2: block expansion, both sides vanish
 5. the same function read with C^2 = 1 (lambda = 0): (S3) gives -1, (S1) gives pi^2/6
 6. localization: 1 - I1 I3/I2^2 = sum_n 4 j_n^2/(x^2+j_n^2)^2, hence 1 < C^2_BPS < 2
 7. two-sided bounds on the OPE coefficient of a single long multiplet below 2
"""
import mpmath as mp

mp.mp.dps = 25


def qL(w):
    return mp.log((w - 1) / w)


def qR(w):
    return 1 / w**2 - 1 / w - 1 / (1 - w) ** 2 + 1 / (1 - w)


def ell(z):
    return -mp.log(z)


def R(z):
    return (1 - z) * (1 + z**3) / z**2


def K(z):
    return R(z) - 2 * ell(z)


def k(D, z):
    return z ** (D + 1) * mp.hyp2f1(D + 1, D + 2, 2 * D + 4, z)


PTS = [mp.mpf(x) for x in ("0.1", "0.5", "0.8", "0.95", "0.99", "0.999", "1")]
ZS = mp.mpf("0.1")


def _small(D, z):
    """K z^-2 k_D - z^(D-3) - ((D-1)/2) z^(D-2) for z < ZS with the cancellation done by hand.
    With G = 2F1 = 1 + g1 z + G2, g1 = (D+1)/2, the difference is
    z^(D-3) [(1-z) G2 - g1 z^2 + (z^3 - z^4) G] + 2 log z z^(D-1) G.
    Subtracting the two 1/z^2 terms numerically loses all digits near z = 0 when D = 1."""
    a, b, c = D + 1, D + 2, 2 * D + 4
    g1 = a * b / c
    t = g1 * z
    G2 = mp.mpf(0)
    m = 1
    while True:
        t *= (a + m) * (b + m) / ((c + m) * (m + 1)) * z
        G2 += t
        m += 1
        if abs(t) < mp.eps * abs(G2) or m > 400:
            break
    G = 1 + g1 * z + G2
    return z ** (D - 3) * ((1 - z) * G2 - g1 * z**2 + (z**3 - z**4) * G) + 2 * mp.log(z) * z ** (D - 1) * G


def IK(D):
    """FP int_0^1 K z^-2 k_D dz. The terms z^(D-3) and ((D-1)/2) z^(D-2) are subtracted and
    added back as 1/(D-2) and 1/2. Finite for D -> 1."""
    D = mp.mpf(D)
    c = (D - 1) / 2
    f = lambda z: K(z) * k(D, z) / z**2 - z ** (D - 3) - c * z ** (D - 2)
    v, e1 = mp.quad(lambda z: _small(D, z), [0, ZS], error=True)
    v2, e2 = mp.quad(f, PTS, error=True)
    assert e1 + e2 < mp.mpf(10) ** -12, (D, e1, e2)
    return v + v2 + 1 / (D - 2) + mp.mpf(1) / 2


def IK_series(D, M=6000):
    """The same number from termwise integration, int_0^1 K z^s dz = 1/(s-1) - 1/s + 1/(s+2) - 1/(s+3) - 2/(s+1)^2."""
    D = mp.mpf(D)
    mom = lambda s: 1 / (s - 1) - 1 / s + 1 / (s + 2) - 1 / (s + 3) - 2 / (s + 1) ** 2
    reg = lambda s: 1 / (s + 2) - 1 / (s + 3) - 2 / (s + 1) ** 2
    c1 = (D + 1) / 2
    t = 1 / (D - 2) + mp.mpf(1) / 2 - c1 / D + reg(D - 1) + c1 * reg(D)
    c = c1
    for m in range(2, M):
        c *= (D + m) * (D + 1 + m) / ((2 * D + 3 + m) * m)
        d = c * mom(D - 1 + m)
        t += d
        if abs(d) * m < mp.mpf(10) ** -18:
            break
    return t


def Il(D):
    D = mp.mpf(D)
    return mp.quad(lambda z: ell(z) * k(D, z) / z**2, [0] + PTS)


def AK(D):
    D = mp.mpf(D)
    return 2 * mp.sin(mp.pi * D / 2) ** 2 / (D - 1) * IK(D)


def Al(D):
    D = mp.mpf(D)
    return 2 * mp.sin(mp.pi * D / 2) ** 2 / (D - 1) * Il(D)


def c2bps(g):
    x = 4 * mp.pi * g
    return 3 * mp.besseli(1, x) * mp.besseli(3, x) / mp.besseli(2, x) ** 2 - 1


def expand(n):
    """Coefficients of x(2x-1)/(x-1) - x - F_B2 = sum_D b_D k_D(x), D = 1, 2, ..., as exact rationals (C^2 = 1)."""
    mp.mp.dps = 80  # the subtractions below cancel many digits for large D
    f = [mp.mpf(0)] * (n + 3)
    f[1] += 2
    for i in range(1, n + 3):
        f[i] -= 1
    f[1] -= 1  # identity
    f[1] -= 1  # F_B2 = x - x 2F1(1,2;4;x)
    c = mp.mpf(1)
    for m in range(n + 2):
        f[1 + m] += c
        c *= mp.mpf(1 + m) * (2 + m) / ((4 + m) * (m + 1))
    b = {}
    for D in range(1, n + 1):
        b[D] = f[D + 1]
        c = b[D]
        for m in range(n + 2 - D):
            f[D + 1 + m] -= c
            c *= mp.mpf(D + 1 + m) * (D + 2 + m) / ((2 * D + 4 + m) * (m + 1))
    mp.mp.dps = 25
    return {D: +v for D, v in b.items()}


if __name__ == "__main__":
    print("1. functional equation, residual of Re q(z+i0) - q(z/(z-1)) - q(1/z)")
    for z in (mp.mpf("0.2"), mp.mpf("0.55"), mp.mpf("0.9")):
        row = []
        for q in (qL, qR):
            row.append(mp.nstr(mp.re(q(z + mp.mpc(0, mp.mpf(10) ** -25))) - q(z / (z - 1)) - q(1 / z), 3))
        print(f"   z={z}: q_L {row[0]}, q_R {row[1]};  q_L(z/(z-1)) - l(z) = {mp.nstr(qL(z/(z-1)) - ell(z), 3)}, q_R(z/(z-1)) - R(z) = {mp.nstr(qR(z/(z-1)) - R(z), 3)}")
    print("   min of K on a grid of (0,1):", mp.nstr(min(K(mp.mpf(i) / 2000) for i in range(1, 2000)), 5), " K(0.999)/(0.001)^3 =", mp.nstr(K(mp.mpf("0.999")) / mp.mpf("0.001") ** 3, 6), "(7/3 expected)")

    print("2. A_K and A_l")
    for D in ("1.05", "1.2", "1.5", "1.8", "1.95", "2.05", "2.5", "3", "3.5", "4", "4.5", "5", "6", "7"):
        print(f"   D={D}: A_K = {mp.nstr(AK(D), 10)},  A_l = {mp.nstr(Al(D), 10)}")
    e = mp.mpf("1e-5")
    print("   A_K'(2) =", mp.nstr((AK(2 + e) - AK(2 - e)) / (2 * e), 10), "  pi^2/2 =", mp.nstr(mp.pi**2 / 2, 10))
    print("   grid 1 < D < 2: max A_K =", mp.nstr(max(AK(1 + mp.mpf(i) / 40) for i in range(1, 40)), 5), "(negative)")

    print("3. quadrature against series for FP int K z^-2 k_D (D = 1 is the limit)")
    for D in (1, "1.3", 3, 5):
        print(f"   D={D}: quadrature {mp.nstr(IK(D), 15)}  series {mp.nstr(IK_series(D), 15)}")

    print("4. generalized free field (C^2 = 2): a_D = Gamma(D+3) Gamma(D+1) (D-1)/Gamma(2D+2), D even")
    x = mp.mpf("0.3")
    aG = lambda D: mp.gamma(D + 3) * mp.gamma(D + 1) * (D - 1) / mp.gamma(2 * D + 2)
    lhs = x + 2 * (x - x * mp.hyp2f1(1, 2, 4, x)) + mp.nsum(lambda n: aG(2 * n) * k(2 * n, x) / (1 - 2 * n), [1, 40])
    print("   block sum at x=0.3:", mp.nstr(lhs, 15), " closed form:", mp.nstr(x * (2 * x - 1) / (x - 1), 15))
    print("   A_K(2n), A_l(2n) vanish:", [mp.nstr(AK(2 * n), 3) for n in (2, 3)], [mp.nstr(Al(2 * n), 3) for n in (1, 2, 3)])

    print("5. lambda = 0: the same f with C^2 = 1; long multiplets at D = 2, 3, 4, ... and the limit D -> 1")
    n = 32
    b = expand(n)
    print("   a_D, D=2..7:", [mp.nstr(b[D] * (1 - D), 8) for D in range(2, 8)], "  a_D/(1-D) at D->1:", mp.nstr(b[1], 8))
    SK = -2 * b[1] * IK(1)  # a_D A_K(D) -> (-b_1 (D-1)) * 2/(D-1) * IK(1)
    Sl = -2 * b[1] * Il(1)
    for D in range(3, n, 2):
        SK += b[D] * (1 - D) * AK(D)
        Sl += b[D] * (1 - D) * Al(D)
        if D in (3, 11, 21, 31):
            print(f"   D<={D}: (3/pi^2) sum a A_K = {mp.nstr(3/mp.pi**2*SK, 12)} (-1 expected);  (6/pi^2) sum a A_l = {mp.nstr(6/mp.pi**2*Sl, 8)} (1 expected, slow)")

    print("6. localization: 1 - I1 I3/I2^2 against sum over zeros of J_2 (4000 zeros; the tail is about 1e-4)")
    j = [mp.besseljzero(2, m) for m in range(1, 4001)]
    for xx in (0.5, 3, 20):
        xx = mp.mpf(xx)
        S = sum(4 * a * a / (xx * xx + a * a) ** 2 for a in j)
        print(f"   x={xx}: {mp.nstr(1 - mp.besseli(1, xx)*mp.besseli(3, xx)/mp.besseli(2, xx)**2, 10)}  {mp.nstr(S, 10)}")
    print("   C^2_BPS at g = 0.01, 0.2, 1, 4, 50:", [mp.nstr(c2bps(g), 8) for g in (0.01, 0.2, 1, 4, 50)])

    print("7. bounds (pi^2/3)(2-C^2)/|A_K(D1)| <= C1^2 <= (pi^2/6)(2-C^2)/A_l(D1); D1 and C1^2 from Cavaglia et al., arXiv:2203.09556")
    data = {"0.2": ("1.136002453", "0.065679029"), "0.4": ("1.358591986", "0.16838882"), "0.6": ("1.509952145", "0.233041731"),
            "1.0": ("1.670227842", "0.2940148737"), "2.0": ("1.819289288", "0.34478716132"), "4.0": ("1.905240630", "0.371889072242")}
    for g, (D1, c1) in data.items():
        C = c2bps(mp.mpf(g))
        lo = mp.pi**2 / 3 * (2 - C) / abs(AK(D1))
        hi = mp.pi**2 / 6 * (2 - C) / Al(D1)
        print(f"   g={g}: C^2_BPS={mp.nstr(C, 8)}  {mp.nstr(lo, 6)} <= {c1} <= {mp.nstr(hi, 6)}")
