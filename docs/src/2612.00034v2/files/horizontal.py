"""Z(A) for all regions A of an Lx x Ly box with D layers of cubes on each side of the plane, as exact polynomials.
Transfer along the x direction of the plane (state = dual spins of one column, both sides of the plane:
6^(2*Ly*D) states; needs Ly*D<=2). Dual spins in Z_6 on the cubes, 0 outside the box; bond weight h(s-s'),
and across the plane h_f(s-s'+3) for cells inside the loop region.

usage: python horizontal.py Lx Ly D [r]     r = a/b (plane coupling r*beta; default 1/1) or 0 (plane plaquettes removed)
"""
import sys
import numpy as np
from flint import fmpz_poly
from cert import hpoly, check_all


def oarr(lst, shape=None):
    a = np.empty(len(lst), dtype=object)
    for i, p in enumerate(lst):
        a[i] = p
    return a if shape is None else a.reshape(shape)


def allZ(Lx, Ly, D, r='1/1'):
    N = 6; n = 2 * Ly * D
    assert N**n <= 6**4, "too many states"
    if r == '0':
        e = 1; h = hpoly(1); c = [fmpz_poly([1])] + [fmpz_poly([0])] * 5   # delta: spins above and below are glued
    else:
        ef, e = map(int, r.split('/')); h = hpoly(e); c = hpoly(ef)
    S = np.indices((N,) * n).reshape(n, -1); h = oarr(h); c = oarr(c); one = fmpz_poly([1])
    # axis of the spin in row y, side t (0 above, 1 below the plane), layer l (0 touches the plane)
    ax = lambda y, t, l: (2 * y + t) * D + l
    base = oarr([one] * N**n)                                             # bonds inside a column, walls in y, ceiling
    for y in range(Ly):
        for t in (0, 1):
            for l in range(D):
                for _ in range((y == 0) + (y == Ly - 1) + (l == D - 1)):
                    base = base * h[S[ax(y, t, l)]]
                if y + 1 < Ly: base = base * h[(S[ax(y, t, l)] - S[ax(y + 1, t, l)]) % N]
                if l + 1 < D: base = base * h[(S[ax(y, t, l)] - S[ax(y, t, l + 1)]) % N]
    end = oarr([one] * N**n)                                              # wall at x=0 and at x=Lx-1
    for a in range(n):
        end = end * h[S[a]]
    cols = []                                                             # column with loop pattern m (bit y)
    for m in range(2**Ly):
        x = base
        for y in range(Ly):
            x = x * c[(S[ax(y, 0, 0)] - S[ax(y, 1, 0)] + 3 * (m >> y & 1)) % N]
        cols.append(x)
    W = oarr([h[(a - b) % N] for a in range(N) for b in range(N)], (N, N))

    def T(v):                                                             # bonds to the next column
        for _ in range(n):
            v = (W @ v.reshape(N, -1)).T.ravel()
        return v
    Z = {}

    def rec(x, v, mask):
        for m in range(2**Ly):
            u = (end if x == 0 else v) * cols[m]; mk = mask | m << (x * Ly)   # cell (x,y) = bit x*Ly+y
            if x == Lx - 1:
                Z[mk] = (u * end).sum()
            else:
                rec(x + 1, T(u), mk)
    rec(0, None, 0)
    return Z, e


if __name__ == "__main__":
    Lx, Ly, D = map(int, sys.argv[1:4]); r = sys.argv[4] if len(sys.argv) > 4 else '1/1'
    Z, e = allZ(Lx, Ly, D, r)
    check_all(Z, Lx * Ly, e, f"horizontal box {Lx}x{Ly}, {D} layer(s) each side, plane coupling r={r}")
