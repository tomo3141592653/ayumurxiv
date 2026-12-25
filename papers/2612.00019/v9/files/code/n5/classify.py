"""Reads classes written by full_enum (lines: k H2 T), builds a Z-basis of each primitive lattice
{(x, xT/k) : x integer, xT = 0 mod k}, rechecks isotropy, primitivity and H^2 exactly, and tests
"product kernel" (product_kernel.py). With --count also the number of lattices in the orbit of the
symmetry group (frame rotations, permutations) for small n, to compare with the lists of Appendix A.
usage: python classify.py classes.txt [--count]"""
import sys, itertools, os
from collections import Counter, defaultdict
from fractions import Fraction
from math import gcd
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from product_kernel import is_product_kernel, line
import numpy as np

def echelon(rows, col0, ncols):
    """integer row echelon form on columns col0..col0+ncols-1, unimodular operations"""
    rows = [r[:] for r in rows]; top = 0
    for c in range(col0, col0 + ncols):
        while True:
            nz = [i for i in range(top, len(rows)) if rows[i][c]]
            if not nz: break
            p = min(nz, key=lambda i: abs(rows[i][c])); rows[top], rows[p] = rows[p], rows[top]
            done = True
            for i in range(top + 1, len(rows)):
                q = rows[i][c] // rows[top][c]
                if q: rows[i] = [a - q * b for a, b in zip(rows[i], rows[top])]
                if rows[i][c]: done = False
            if done:
                if rows[top][c] < 0: rows[top] = [-a for a in rows[top]]
                for i in range(top):
                    q = rows[i][c] // rows[top][c]
                    if q: rows[i] = [a - q * b for a, b in zip(rows[i], rows[top])]
                top += 1; break
    return rows, top

def det(M):
    M = [[Fraction(int(x)) for x in r] for r in M]; n = len(M); d = Fraction(1)
    for c in range(n):
        p = next((i for i in range(c, n) if M[i][c]), None)
        if p is None: return 0
        if p != c: M[c], M[p] = M[p], M[c]; d = -d
        d *= M[c][c]
        for i in range(c + 1, n):
            f = M[i][c] / M[c][c]
            if f: M[i] = [a - f * b for a, b in zip(M[i], M[c])]
    return d

def lattice(k, T):
    n = len(T)
    rows = [[int(i == j) for j in range(n)] + list(T[i]) for i in range(n)]
    rows += [[0] * n + [k * int(i == j) for j in range(n)] for i in range(n)]
    ech, top = echelon(rows, n, n)
    X = [r[:n] for r in ech[top:]]
    assert len(X) == n and abs(det(X)) == k, (k, T)
    R = []
    for x in X:
        y = [sum(x[i] * T[i][j] for i in range(n)) for j in range(n)]
        assert all(v % k == 0 for v in y); R.append(x + [v // k for v in y])
    return R

def read(path):
    for line in open(path):
        a = list(map(int, line.split())); n = int(round((len(a) - 2) ** .5))
        yield a[0], a[1], [a[2 + n * i:2 + n * i + n] for i in range(n)]

def certificate(R):
    """True iff markings are exhibited: m_j primitive with m_1 - m_k in L (tested by orthogonality to the
    basis; L is its own orthogonal complement) and w in L with <w_j, m_j> = 1 for all j. Then L contains
    K(l,m) with l_j = w_j, and both are primitive of rank n, so L = K(l,m)."""
    n = len(R); m = [None] * n
    for k in range(1, n):
        v = line(np.array(R), n, 0, k)
        if v is None: return False
        a, b = (v[0], v[n]), (v[k], v[n + k])
        if m[0] is None: m[0] = a
        s = 1 if a == m[0] else -1
        if (s * a[0], s * a[1]) != m[0]: return False
        m[k] = (-s * b[0], -s * b[1])
    if any(gcd(*x) != 1 for x in m): return False
    pair = lambda x, y: x[0] * y[1] - x[1] * y[0]
    for k in range(1, n):
        if any(pair((r[0], r[n]), m[0]) != pair((r[k], r[n + k]), m[k]) for r in R): return False
    # so <l_j, m_j> is the same integer p(l) for all j; need p onto Z
    return gcd(*[pair((r[0], r[n]), m[0]) for r in R]) == 1

def hnf(R):
    e, t = echelon(R, 0, len(R[0])); return tuple(map(tuple, e))

if __name__ == "__main__":
    cnt = Counter(); ex = defaultdict(list); orb = defaultdict(set)
    for k, h2, T in read(sys.argv[1]):
        R = lattice(k, T); n = len(R); A = np.array(R, dtype=object)
        C, D = A[:, :n], A[:, n:]
        assert not (C.dot(D.T) - D.dot(C.T)).any()
        assert det(A.dot(A.T).tolist()) == h2
        ok = is_product_kernel(np.array(R)); assert ok == certificate(R)
        cnt[h2, ok] += 1; ex[h2, ok].append((k, T, R))
        if "--count" in sys.argv:
            for p in itertools.permutations(range(n)):
                P = A[:, list(p) + [n + q for q in p]]
                for rot in itertools.product(range(4), repeat=n):
                    Q = P.copy()
                    for j, r in enumerate(rot):
                        for _ in range(r): Q[:, j], Q[:, n + j] = -Q[:, n + j].copy(), Q[:, j].copy()
                    for s in (1, -1):
                        S = Q.copy(); S[:, n:] *= s; orb[h2].add(hnf(S.tolist()))
    for (h, ok), c in sorted(cnt.items()):
        print(f"H^2={h} {'product' if ok else 'NOT product'}: {c} classes" + (f"; lattices with this H^2: {len(orb[h])}" if orb else ""))
    bad = [h for h, ok in cnt if not ok]
    if bad:
        for k, T, R in ex[min(bad), False]: print("first non-product, H^2 =", min(bad), " k =", k, " T =", T, " basis", R)
