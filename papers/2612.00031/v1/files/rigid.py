"""Lemma R of proof.md: the translation-invariant part of P_L.

For real x and y in (0,inf)^n:  |f_L(x+iy)|^2 = sum_m q_m(x) y^m  (m in {0,1,2}^n), where every q_m is a polynomial in x
that is >= 0 on R^n (Lemma 2.1(iii) for the sheared real Lagrangian).  For Re y_j > 0, y = y' + i sigma,
    |P_L(y)| = |f_L(-sigma+iy')| |f_L(sigma+iy')| >= sum_m sqrt(q_m(sigma) q_m(-sigma)) y'^m >= P^rig(y'),
    P^rig(y') = sum over the m with q_m constant of q_m y'^m     (Cauchy-Schwarz).
P^rig has nonnegative coefficients, so on T(r) (Re y_j >= u_j):  |P_L| >= P^rig(u).

q_m(x) = sum_{A subset M1} i^(2|A|-|M1|) g_{M2+A}(x) g_{M2+(M1-A)}(x),  g_S = d^S f,  M2 = {m_j=2}, M1 = {m_j=1}
(from f(x+iy) = sum_S (iy)^S g_S(x)).  q_m has degree <= 2 in each x_j, so it is constant iff it takes one value on
the grid {-1,0,1}^n.  All of this is exact integer arithmetic in numpy int64.  No overflow: the coefficients c_T of f_L are distinct
transversal minors, so sum c_T^2 <= H^2; on the grid |g_S| <= sum |c_T| <= sqrt(2^n H^2), and every partial sum in q
is at most 2^n * 2^n H^2 in absolute value (< 9e6 for n = 7, H^2 <= 543).
"""
import itertools, math
from fractions import Fraction as Fr
import numpy as np

_grid = {}
def grid(n):
    if n not in _grid: _grid[n] = np.array(list(itertools.product((-1, 0, 1), repeat=n)), dtype=np.int64).T   # (n, 3^n)
    return _grid[n]

def rigid_part(c, n):
    "dict m (tuple in {0,1,2}^n) -> integer q_m, for the m with q_m constant and nonzero"
    X = grid(n); N = X.shape[1]
    # G[S] = values of d^S f on the grid: contract the variables not in S, keep coefficient 1 on those in S
    G = np.zeros((1 << n, N), dtype=np.int64)
    for S in range(1 << n):
        v = np.zeros(N, dtype=np.int64)
        for T in range(1 << n):
            if T & S == S and c[T]:
                t = np.full(N, c[T], dtype=np.int64)
                for j in range(n):
                    if (T >> j & 1) and not (S >> j & 1): t = t * X[j]
                v += t
        G[S] = v
    out = {}
    for m in itertools.product((0, 1, 2), repeat=n):
        M1 = [j for j in range(n) if m[j] == 1]
        if len(M1) % 2: continue                      # these q_m vanish identically
        M2 = sum(1 << j for j in range(n) if m[j] == 2); q = np.zeros(N, dtype=np.int64)
        for A in range(1 << len(M1)):
            a = sum(1 << M1[t] for t in range(len(M1)) if A >> t & 1); b = sum(1 << j for j in M1) ^ a
            e = (2 * bin(A).count('1') - len(M1)) % 4  # i^e, e even
            q += (1 if e == 0 else -1) * G[M2 | a] * G[M2 | b]
        if (q == q[0]).all() and q[0] != 0:
            assert q[0] > 0; out[m] = int(q[0])
    return out

def Prig(rp, u):
    "exact value at a rational point u (list of Fractions)"
    tot = Fr(0)
    for m, q in rp.items():
        t = Fr(q)
        for j, e in enumerate(m):
            if e: t *= u[j] ** e
        tot += t
    return tot

def fPrig(rp_arr, u):
    ms, qs = rp_arr
    return float((qs * np.prod(np.power(u[None, :], ms), axis=1)).sum())

def as_arrays(rp):
    return np.array(list(rp.keys()), dtype=float).reshape(-1, len(next(iter(rp))) if rp else 0), np.array(list(rp.values()), dtype=float)
