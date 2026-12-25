"""Is a primitive Lagrangian L a boundary kernel K(l, m) of Sigma_{0,n} x S^1 in some markings?
Criterion (Section 6): for every k > 1, L ∩ (U_1 ⊕ U_k) is a line whose generator has primitive
components in both tori; with m_1, -m_k these components, P = {sum y_j m_j : sum y_j = 0} lies in
L, and the pairing b -> <pi_1 b, m_1> maps L onto Z (g = 1).
Rows of a basis matrix are in the coordinates (e_1..e_n, f_1..f_n).
Usage: python product_kernel.py <npy of lattices> [...]   (prints counts by H^2)
"""
import sys
from collections import Counter
from fractions import Fraction
from math import gcd

import numpy as np
import sympy as sp


def line(Bm, n, i, k):
    """generator of L ∩ (U_i ⊕ U_k) if it has rank one, else None"""
    other = [c for c in range(2 * n) if c % n not in (i, k)]
    ns = sp.Matrix(Bm[:, other].tolist()).T.nullspace()
    if len(ns) != 1:
        return None
    c = ns[0]
    v = [sum(c[r] * int(Bm[r, col]) for r in range(Bm.shape[0])) for col in range(2 * n)]
    den = 1
    for x in v:
        den = den * Fraction(x).denominator // gcd(den, Fraction(x).denominator)
    v = [int(Fraction(x) * den) for x in v]
    g = 0
    for x in v:
        g = gcd(g, x)
    return [x // g for x in v]


def is_product_kernel(Bm):
    n = Bm.shape[0]
    m = [None] * n
    for k in range(1, n):
        lam = line(Bm, n, 0, k)
        if lam is None:
            return False
        a, b = (lam[0], lam[n]), (lam[k], lam[n + k])
        if gcd(*a) != 1 or gcd(*b) != 1:
            return False
        if m[0] is None:
            m[0] = a
        elif a == (-m[0][0], -m[0][1]):
            b = (-b[0], -b[1])
        elif a != m[0]:
            return False
        m[k] = (-b[0], -b[1])
    # g: gcd of <pi_1 b, m_1> over a basis, with <e, f> = 1
    g = 0
    for r in range(n):
        g = gcd(g, int(Bm[r, 0]) * m[0][1] - int(Bm[r, n]) * m[0][0])
    return g == 1


if __name__ == "__main__":
    for path in sys.argv[1:]:
        L = np.load(path)
        cnt = Counter()
        for Bm in L:
            h2 = int(round(np.linalg.det((Bm @ Bm.T).astype(float))))
            cnt[(h2, is_product_kernel(Bm))] += 1
        print(path)
        for (h2, ok), c in sorted(cnt.items()):
            print(f"  H^2={h2} {'product kernel' if ok else 'NOT a product kernel'}: {c}")
    # the two examples of Section 6
    ex3 = np.array([[1, 1, 1, -1, 0, 0], [1, 0, 0, 1, -2, 0], [0, 0, 0, 0, 1, -1]])  # (e1 e2 e3 | f1 f2 f3)
    ex4 = np.hstack([np.eye(4, dtype=int), np.array([[0, 1, 0, 0], [1, 0, 1, 0], [0, 1, 0, 1], [0, 0, 1, 0]])])
    for name, Bm in (("n=3 example of Corollary 13", ex3), ("n=4 (I B), B = path", ex4)):
        print(name, "H^2 =", int(round(np.linalg.det((Bm @ Bm.T).astype(float)))), "product kernel:", is_product_kernel(Bm))
