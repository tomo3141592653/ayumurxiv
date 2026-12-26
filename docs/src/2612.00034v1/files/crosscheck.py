"""Three independent computations of the polynomials Z(A), compared coefficient by coefficient.

(a) horizontal.py  dual spins, transfer along the plane
(b) vertical.py    dual spins/fluxes, transfer normal to the plane, Fourier transforms in Z[omega]
(c) below          no duality at all for the upper half: plaquette fluxes f in Z_6 with weight z^{e(f)}, summed under the
                   conservation law of every cube (one layer on each side only), then Z(A)=sum_F prod w(F_x)(-1)^{F(A)} U(F)^2
(a)=(b) up to the constant 6^(2n(D-1)) (divided by 6^n when r=0); (b) = 6^(2n) (c): the sum over the dual spins of
one layer carries a factor 6^n per half box that the sum over fluxes does not.

usage: python crosscheck.py
"""
import itertools
from flint import fmpz_poly
from cert import E6, mono
import horizontal, vertical


def flux_sum(Lx, Ly):
    """One layer each side, isotropic. U(F) = number-weighted sum over the fluxes through the side walls, the ceiling
    and the plaquettes between neighbouring cubes of the upper layer, given the fluxes F through the plane."""
    n = Lx * Ly; w = [mono(k) for k in E6]; one = fmpz_poly([1]); zero = fmpz_poly([0])
    ext = []                                   # ext[x][t]: weight of the outer plaquettes of cube x carrying total flux t out
    for x in range(Lx):
        for y in range(Ly):
            v = [one] + [zero] * 5
            for _ in range(1 + (x == 0) + (x == Lx - 1) + (y == 0) + (y == Ly - 1)):
                v = [sum((v[g] * w[(f - g) % 6] for g in range(6)), zero) for f in range(6)]
            ext.append(v)
    bd = [(x * Ly + y, (x + 1) * Ly + y) for x in range(Lx - 1) for y in range(Ly)] + \
         [(x * Ly + y, x * Ly + y + 1) for x in range(Lx) for y in range(Ly - 1)]
    by = {}                                    # internal plaquettes: net flux out of every cube -> weight
    for g in itertools.product(range(6), repeat=len(bd)):
        d = [0] * n; p = one
        for (a, b), t in zip(bd, g):
            d[a] += t; d[b] -= t; p = p * w[t]
        d = tuple(t % 6 for t in d); by[d] = by.get(d, zero) + p
    Z = [zero] * 2**n
    for F in itertools.product(range(6), repeat=n):
        U = zero
        for d, p in by.items():
            for x in range(n):
                p = p * ext[x][-(F[x] + d[x]) % 6]   # conservation in cube x
            U = U + p
        s = U * U
        for t in F:
            s = s * w[t]
        for A in range(2**n):
            Z[A] = Z[A] - s if sum(F[x] for x in range(n) if A >> x & 1) % 2 else Z[A] + s
    return Z


if __name__ == "__main__":
    ok = True
    for Lx, Ly, D in [(2, 1, 1), (3, 1, 1), (4, 1, 1), (5, 1, 1), (6, 1, 1), (2, 2, 1), (3, 2, 1), (2, 1, 2), (3, 1, 2), (4, 1, 2), (5, 1, 2)]:
        for r in ('1/1', '1/2', '0'):
            n = Lx * Ly
            a, _ = horizontal.allZ(Lx, Ly, D, r); b, _ = vertical.allZ(Lx, Ly, D, r)
            k = 6**(2 * n * (D - 1)); same = all(a[A] * 6**n == b[A] * k for A in a) if r == '0' else all(a[A] == b[A] * k for A in a)
            ok &= same
            print(f"(a)=(b)  {Lx}x{Ly}, {D} layer(s), r={r}: {2**n} polynomials of degree {a[0].degree()}: {'identical' if same else 'DIFFERENT'}", flush=True)
    for Lx, Ly in [(2, 1), (3, 1), (2, 2), (4, 1)]:
        c = flux_sum(Lx, Ly); b, _ = vertical.allZ(Lx, Ly, 1); same = all(c[A] * 36**(Lx * Ly) == b[A] for A in b); ok &= same
        print(f"6^(2n)(c)=(b)  {Lx}x{Ly}, 1 layer, r=1/1: {'identical' if same else 'DIFFERENT'}", flush=True)
    print("ALL IDENTICAL" if ok else "MISMATCH")
