"""Z(A) for all regions A of an Lx x Ly box with D layers of cubes on each side of the plane, as exact polynomials.
Transfer in the direction normal to the plane (state = dual spins of one layer, 6^(Lx*Ly) states; needs Lx*Ly<=6).

  V_top(s) = L(s) prod_x h(s_x)                       (ceiling)
  V_l(s)   = L(s) sum_{s'} prod_x h(s_x-s'_x) V_{l+1}(s')
  Z(A)     = sum_F prod_x w_f(F_x) (-1)^{F_x 1_A(x)} Vhat(F)^2,   Vhat(F)=sum_s V(s) omega^{F.s},  omega=exp(i pi/3)

L(s) = product of h over the bonds inside the layer and to the side walls (dual spin 0 outside the box).
The convolution with h is done as Fourier transform, multiplication by the monomial z^{e(F)}, inverse transform.
Fourier transforms over Z_6^n are exact in Z[omega] (omega^2=omega-1): a value is a pair (a,b) = a+b*omega of integer
polynomials and multiplication by omega^k is a signed permutation/addition of the pair. No division except the exact
division by 6^n after the inverse transform (checked). With this division the program's Z(A) is the formula above
divided by 6^(2n(D-1)); the sum over dual spins computed by horizontal.py is larger than the program's Z(A) by 6^(2n(D-1)) (for r=0, where horizontal.py uses a delta function across the plane, divide that by 6^n).

usage: python vertical.py Lx Ly D [r]      r = a/b (plane coupling r*beta; default 1/1) or 0 (plane plaquettes removed)
"""
import sys
import numpy as np
from flint import fmpz_poly
from cert import hpoly, mono, E6, check_all


def oarr(lst, shape=None):
    a = np.empty(len(lst), dtype=object)
    for i, p in enumerate(lst):
        a[i] = p
    return a if shape is None else a.reshape(shape)


def mul_omega(a, b, k):
    """(a+b w) w^k for k mod 6, with w^2=w-1."""
    k %= 6
    if k == 0: return a, b
    if k == 1: return -b, a + b
    if k == 2: return -a - b, a
    if k == 3: return -a, -b
    if k == 4: return b, -a - b
    return a + b, -a


def dft(a, b, n, sign):
    """In place, along every axis: out[F] = sum_s w^{sign*F*s} in[s]. a, b: object arrays of shape (6,)*n, n>=2.
    Done in six chunks along a second axis so that the temporaries are one sixth of an array."""
    for ax in range(n):
        c = (ax + 1) % n
        A = np.moveaxis(a, (ax, c), (0, 1)); B = np.moveaxis(b, (ax, c), (0, 1))      # views
        for j in range(6):
            ia = [A[s, j] for s in range(6)]; ib = [B[s, j] for s in range(6)]
            oa = []; ob = []
            for F in range(6):
                sa = sb = None
                for s in range(6):
                    ta, tb = mul_omega(ia[s], ib[s], sign * F * s)
                    sa = ta if sa is None else sa + ta
                    sb = tb if sb is None else sb + tb
                oa.append(sa); ob.append(sb)
            for F in range(6):
                A[F, j] = oa[F]; B[F, j] = ob[F]
    return a, b


def allZ(Lx, Ly, D, r='1/1'):
    n = Lx * Ly
    assert 2 <= n <= 6, "6^n states of polynomials: keep 2<=Lx*Ly<=6"
    if r == '0':
        e, ef = 1, 0
    else:
        ef, e = map(int, r.split('/'))        # z = y^e, plane weight z_f = y^ef
    h = oarr(hpoly(e)); zero = fmpz_poly([0]); one = fmpz_poly([1])
    S = np.indices((6,) * n)                  # S[i] = value of the spin of cell i; cell i=(x,y), i=x*Ly+y
    cell = lambda x, y: x * Ly + y
    L = oarr([one] * 6**n, (6,) * n)
    for x in range(Lx):
        for y in range(Ly):
            for _ in range((x == 0) + (x == Lx - 1) + (y == 0) + (y == Ly - 1)):
                L = L * h[S[cell(x, y)]]                                   # side walls
            if x + 1 < Lx: L = L * h[(S[cell(x, y)] - S[cell(x + 1, y)]) % 6]
            if y + 1 < Ly: L = L * h[(S[cell(x, y)] - S[cell(x, y + 1)]) % 6]
    V = L
    for i in range(n):
        V = V * h[S[i]]                                                    # ceiling
    Esum = sum(np.array(E6)[S[i]] for i in range(n))                       # e(F) = sum_x e(F_x)
    monos = oarr([mono(k * e) for k in range(4 * n + 1)])
    zeros = lambda: oarr([zero] * 6**n, (6,) * n)
    for _ in range(D - 1):
        a, b = dft(V.copy(), zeros(), n, +1); del V
        a = a * monos[Esum]; b = b * monos[Esum]
        a, b = dft(a, b, n, -1)
        assert all(t == 0 for t in b.ravel()), "inverse transform not real"
        del b
        q = a // 6**n
        assert all(t == 0 for t in (q * 6**n - a).ravel()), "division by 6^n not exact"
        del a
        V = L * q; del q
    a, b = dft(V.copy(), zeros(), n, +1); del V
    assert all(t == 0 for t in b.ravel()), "Vhat not real"                 # V(s)=V(-s)
    del b
    monf = oarr([mono(k * ef) for k in range(4 * n + 1)])
    M = np.empty((2,) * n, dtype=object); first = [True, True]
    for F0 in range(6):                                                    # sum over F with given parities of prod w_f(F_x) Vhat(F)^2
        m = a[F0] * a[F0] * monf[Esum[F0]]
        for ax in range(n - 1):
            m = np.moveaxis(m, ax, 0)
            new = np.empty((2,) + m.shape[1:], dtype=object)
            new[0] = m[0] + m[2] + m[4]; new[1] = m[1] + m[3] + m[5]
            m = np.moveaxis(new, 0, ax)
        if first[F0 % 2]:
            M[F0 % 2] = m; first[F0 % 2] = False
        else:
            M[F0 % 2] = M[F0 % 2] + m
    del a
    for ax in range(n):                                                    # Z(A) = sum_e (-1)^{e.A} M(e)
        M = np.moveaxis(M, ax, 0)
        new = np.empty_like(M)
        new[0] = M[0] + M[1]; new[1] = M[0] - M[1]
        M = np.moveaxis(new, 0, ax)
    Z = {}
    for A in range(2**n):
        Z[A] = M[tuple(A >> i & 1 for i in range(n))]
    return Z, e


if __name__ == "__main__":
    Lx, Ly, D = map(int, sys.argv[1:4]); r = sys.argv[4] if len(sys.argv) > 4 else '1/1'
    Z, e = allZ(Lx, Ly, D, r)
    check_all(Z, Lx * Ly, e, f"vertical   box {Lx}x{Ly}, {D} layer(s) each side, plane coupling r={r}")
