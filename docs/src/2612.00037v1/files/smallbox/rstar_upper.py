"""4x1 one layer: P>0 for every r >= c (codex 2612.00034 solve-review, sec. 1), c = 20422615/10^11 by default.

For 0<z<1 and r>=c: 0 < z^r <= z^c < U_c(z) = 1 - sum_{j<=30} floor(B a_j)/B (1-z)^j, a_1=c, a_{j+1}=a_j (j-c)/(j+1)
(z^c = 1 - sum_j a_j (1-z)^j with a_j>0; truncating and flooring only increases it). Put w = U_c(z)/(1+v), v>0.
P/w^l = sum_t p_t w^{t-l}; times (1+v)^{h-l}: sum_m G_m(z) v^m, G_m = sum_t C(h-t,m) p_t U^{t-l}.
If every G_m >= 0 on (0,1) and one has no zero there, P>0 on the whole region. Each G_m is checked with Descartes'
rule on the Moebius image of sub-intervals (bisection), exact arithmetic in flint.
usage: python rstar_upper.py [c_num c_den]
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))   # vertical.py, all_r.py, cert.py are from ayumuRxiv:2612.00034v2
from fractions import Fraction as Fr
from math import comb, floor
from flint import fmpz_poly, fmpq_poly, fmpq
from all_r import table
ZERO = fmpz_poly([0])
c = Fr(int(sys.argv[1]), int(sys.argv[2])) if len(sys.argv) > 2 else Fr(20422615, 10**11)
B = 10**17; n = 4; M = table(4, 1)
Z = [[sum((M[e][k] * (-1)**bin(e & A).count('1') for e in range(2**n)), ZERO) for k in range(4 * n + 1)] for A in range(2**n)]
a = c; U = fmpq_poly([1]); om = fmpq_poly([1, -1])
for j in range(1, 31):
    U -= fmpq_poly([fmpq(floor(B * a), B)]) * om**j
    a = a * (j - c) / (j + 1)


def descartes_pos(g, lo, hi, depth=0, maxd=14):
    """True if g>0 on the open interval (lo,hi) (proved by sign-uniform Moebius coefficients after bisection)."""
    h = g(fmpq_poly([fmpq(lo.numerator, lo.denominator), fmpq((hi - lo).numerator, (hi - lo).denominator)]))
    h = h.numer()                                   # positive multiple: denominator is positive
    co = [int(t) for t in h.coeffs()]
    rev = fmpz_poly(co[::-1])(fmpz_poly([1, 1]))   # (1+u)^d h(1/(1+u))
    q = [int(t) for t in rev.coeffs()]
    if all(t >= 0 for t in q) and any(t > 0 for t in q):
        return True
    if all(t <= 0 for t in q) or depth >= maxd:
        return False
    m = (lo + hi) / 2
    return descartes_pos(g, lo, m, depth + 1, maxd) and g(fmpq(m.numerator, m.denominator)) > 0 and descartes_pos(g, m, hi, depth + 1, maxd)


def mul(p, q):
    o = [ZERO] * (len(p) + len(q) - 1)
    for i, s in enumerate(p):
        for j, t in enumerate(q):
            if s != 0 and t != 0:
                o[i + j] = o[i + j] + s * t
    return o


Upow = [fmpq_poly([1])]
for _ in range(40):
    Upow.append(Upow[-1] * U)
N = 0; bad = []
for i in range(n):
    for j in range(i + 1, n):
        for S in range(2**n):
            if S >> i & 1 or S >> j & 1:
                continue
            P = [s - t for s, t in zip(mul(Z[S | 1 << i | 1 << j], Z[S]), mul(Z[S | 1 << i], Z[S | 1 << j]))]
            while P and P[-1] == 0:
                P.pop()
            l = next(k for k, p in enumerate(P) if p != 0); h = len(P) - 1; N += 1
            G = [sum((fmpq_poly(P[t]) * comb(h - t, m) * Upow[t - l] for t in range(l, h - m + 1)), fmpq_poly([0])) for m in range(h - l + 1)]
            ok_all = True; strict = False
            for g in G:
                if g == 0:
                    continue
                if descartes_pos(g, Fr(0), Fr(1)):
                    strict = True
                else:
                    ok_all = False; break
            if not (ok_all and strict):
                bad.append((i, j, bin(S)))
            print(i, j, bin(S), "ok" if ok_all and strict else "NOT PROVED", flush=True)
print(f"c = {c} = {float(c)}: proved P>0 for all r>=c on {N - len(bad)}/{N} triples; not proved {bad}")
