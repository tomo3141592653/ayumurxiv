"""The plane coupling r as a continuous variable (one layer on each side): D>0 for all beta>0 and ALL r > 1/b at once.

By the flux representation, Z(A) = sum_k c_k(z) z_f^k with z_f = z^r the fugacity of the plane and c_k integer
polynomials in z. Put z = y^b and z_f = y t. Then 0<y<1, 0<t<1 is exactly beta>0, r>1/b. With t = 1/(1+v),
(1+v)^d P = sum_m q_m(y) v^m, and if every q_m is zero or passes the coefficient test of Lemma 3 (and not all are zero),
then P>0 for all v>0 and all 0<y<1. The case t=1 (r=1/b exactly) is the ordinary computation.
Written by the reviewing agent (review/review-1.md, part C); checked against vertical.py at r=1/2.

usage: python all_r.py Lx Ly b
"""
import sys
import itertools
from math import comb
import numpy as np
from flint import fmpz_poly
import vertical
from cert import E6, hpoly, mono, sign_by_coefficients

ZERO = fmpz_poly([0])


def table(Lx, Ly):
    """M[eps][k] = sum over fluxes F with parities eps and sum_x e(F_x) = k of (Vhat(F)/6^n)^2, polynomials in z."""
    n = Lx * Ly; h = vertical.oarr(hpoly(1)); S = np.indices((6,) * n); L = vertical.oarr([fmpz_poly([1])] * 6**n, (6,) * n)
    c = lambda x, y: x * Ly + y
    for x in range(Lx):
        for y in range(Ly):
            for _ in range(1 + (x == 0) + (x == Lx - 1) + (y == 0) + (y == Ly - 1)):
                L = L * h[S[c(x, y)]]
            if x + 1 < Lx: L = L * h[(S[c(x, y)] - S[c(x + 1, y)]) % 6]
            if y + 1 < Ly: L = L * h[(S[c(x, y)] - S[c(x, y + 1)]) % 6]
    a, b = vertical.dft(L.copy(), vertical.oarr([ZERO] * 6**n, (6,) * n), n, 1)
    M = [[ZERO] * (4 * n + 1) for _ in range(2**n)]
    for F in itertools.product(range(6), repeat=n):
        assert b[F] == 0
        q, r = divmod(a[F], fmpz_poly([6**n])); assert r == 0
        M[sum((f & 1) << i for i, f in enumerate(F))][sum(E6[f] for f in F)] += q * q
    return M


if __name__ == '__main__':
    Lx, Ly, b = map(int, sys.argv[1:4]); n = Lx * Ly; M = table(Lx, Ly); K = 4 * n
    Z = [[sum((M[e][k] * (-1)**bin(e & A).count('1') for e in range(2**n)), ZERO) for k in range(K + 1)] for A in range(2**n)]
    sub = lambda p, m: fmpz_poly([int(p[i // m]) if i % m == 0 else 0 for i in range(p.degree() * m + 1)]) if p != 0 else p
    chk = vertical.allZ(Lx, Ly, 1, '1/2')[0]                      # consistency at r=1/2: z=y^2, z_f=y
    assert all(sum((sub(Z[A][k], 2) * mono(k) for k in range(K + 1)), ZERO) * 36**n == chk[A] for A in range(2**n))

    def mul(p, q):
        o = [ZERO] * (2 * K + 1)
        for i, s in enumerate(p):
            if s != 0:
                for j, t in enumerate(q):
                    if t != 0:
                        o[i + j] = o[i + j] + s * t
        return o

    def test(co):
        """co[k](z) z_f^k. True if all coefficients q_m(y) are certified >=0 and at least one is >0."""
        while co and co[-1] == 0:
            co = co[:-1]
        lo = next(k for k, c in enumerate(co) if c != 0)
        co = [sub(c, b) * mono(k) for k, c in enumerate(co)][lo:]; d = len(co) - 1
        r = [sign_by_coefficients(sum((co[k] * comb(d - k, m) for k in range(d - m + 1)), ZERO)) for m in range(d + 1)]
        return all(x in (0, 1) for x in r) and 1 in r

    zok = all(test(Z[A]) for A in range(2**n))
    bad = []; N = 0
    for i in range(n):
        for j in range(i + 1, n):
            for S in range(2**n):
                if S >> i & 1 or S >> j & 1:
                    continue
                p = mul(Z[S | 1 << i | 1 << j], Z[S]); q = mul(Z[S | 1 << i], Z[S | 1 << j]); N += 1
                if not test([s - t for s, t in zip(p, q)]):
                    bad.append((i, j, bin(S)))
    print(f"box {Lx}x{Ly}, 1 layer, all r > 1/{b}: Z(S)>0 certified: {zok};  triples certified positive: {N - len(bad)}/{N}  {bad[:8]}")
    print("    RESULT: D>0 for all beta>0, all r>1/%d and all A,B with A\\B, B\\A non-empty (proved)" % b if zok and not bad
          else "    RESULT: no conclusion", flush=True)
