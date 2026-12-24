"""Random tests of the lemmas used in the induction step of n5_bound.md (exact arithmetic).
For random indecomposable primitive Lagrangians L on n tori and every torus j:
 (i)   H^2 = |A|^2 + |B|^2 + 2D, 4D <= H^2, |A| >= H(L_f), |B| >= H(L_e)
 (ii)  L_e or L_f is indecomposable
 (iii) D >= 2n-4 unless N = L cap V' is a hyperplane {sum y_k v_k : h.y=0} in coordinate frames
 (iv)  if L_e or L_f is a product kernel and N does not relate torus 1 of V' to all others: D >= (n-2)^2
usage: python check_step.py n trials seed   (random lattices)
       python check_step.py classes.txt     (all lattices listed by full_enum)"""
import sys, random
import numpy as np
from classify import echelon, det, lattice, read
from product_kernel import is_product_kernel
from fractions import Fraction
from math import lcm

def gram(R): A = np.array(R, dtype=object); return int(det(A.dot(A.T).tolist()))
def rank(R): return echelon([list(r) for r in R], 0, len(R[0]))[1] if R else 0
def kernel(M):  # integer x with x M = 0, a primitive basis
    r = len(M); rows = [[int(i == j) for j in range(r)] + list(M[i]) for i in range(r)]
    e, t = echelon(rows, r, len(M[0])); return [x[:r] for x in e[t:]]
def saturate(R):  # primitive closure of the row lattice
    K = kernel([list(c) for c in zip(*R)]); return kernel([list(c) for c in zip(*K)])
def cols(R, c): return [[r[i] for i in c] for r in R]
def split(R):
    n = len(R[0]) // 2
    for m in range(1, 2 ** n - 1):
        A = [i for i in range(n) if m >> i & 1]; Ac = [i for i in range(n) if not m >> i & 1]
        if rank(cols(R, A + [n + i for i in A])) + rank(cols(R, Ac + [n + i for i in Ac])) == n: return True
    return False
def reduce_(R, j, coord):  # {l : coordinate coord of torus j is 0}, projected away from j, saturated
    n = len(R[0]) // 2; keep = [i for i in range(2 * n) if i % n != j]
    K = kernel([[r[j + n * coord]] for r in R])
    return saturate(cols([[sum(c * r[i] for c, r in zip(k, R)) for i in range(2 * n)] for k in K], keep))
def cdet(R, j, part):  # det of iC+D with column j replaced by C_j or D_j, as (re, im) through exact integers
    n = len(R)
    def rec(c, M):  # multilinear expansion over the columns
        if c == n: return (int(det(M)), 0)
        opts = [(0, part)] if c == j else [(1, 0), (0, 1)]
        re = im = 0
        for pw, which in opts:
            x, y = rec(c + 1, [m + [R[r][c + n * which]] for r, m in enumerate(M)])
            if pw: x, y = -y, x
            re += x; im += y
        return re, im
    return rec(0, [[] for _ in R])

def random_lattices(n, trials):
    while trials:
        q = random.choice([1, 1, 2, 3]); p0 = random.choice([.3, .5, .8])
        S = [[Fraction(0)] * n for _ in range(n)]
        for i in range(n):
            for j in range(i, n):
                if random.random() < p0: S[i][j] = S[j][i] = Fraction(random.randint(-2, 2), q)
        den = lcm(*[x.denominator for r in S for x in r])
        R = saturate([[den * int(i == j) for j in range(n)] + [int(den * x) for x in S[i]] for i in range(n)])
        if not split(R): trials -= 1; yield R

if __name__ == "__main__":
    st = dict(lattices=0, tori=0, one_split=0, type_N=0, product_reduction=0, minD_nontype=None, minD_product=None)
    if len(sys.argv) == 4:
        n, trials, seed = map(int, sys.argv[1:4]); random.seed(seed); source = random_lattices(n, trials)
    else:
        source = [lattice(k, T) for k, h, T in read(sys.argv[1])]; n = len(source[0])
    for R in source:
        st["lattices"] += 1; H2 = gram(R)
        for j in range(n):
            st["tori"] += 1; keep = [i for i in range(2 * n) if i % n != j]
            Nker = kernel([[r[j], r[j + n]] for r in R])
            N = cols([[sum(c * r[i] for c, r in zip(k, R)) for i in range(2 * n)] for k in Nker], keep)
            a, b = cdet(R, j, 0), cdet(R, j, 1); A2, B2 = a[0]**2 + a[1]**2, b[0]**2 + b[1]**2
            assert (H2 - A2 - B2) % 2 == 0; D = (H2 - A2 - B2) // 2
            piR, _ = echelon([[r[j], r[j + n]] for r in R], 0, 2); d = abs(piR[0][0] * piR[1][1])
            assert D == d * d * gram(N) and 4 * D <= H2 and A2 >= 1 and B2 >= 1
            red = [reduce_(R, j, 0), reduce_(R, j, 1)]
            assert A2 >= gram(red[0]) and B2 >= gram(red[1])
            sp = [split(x) for x in red]; assert not all(sp), ("both split", R, j); st["one_split"] += any(sp)
            m = n - 1; zero = [all(r[c] == 0 for r in N) for c in range(2 * m)]
            if sum(zero) == m and all(zero[c] or zero[c + m] for c in range(m)): st["type_N"] += 1
            else:
                assert D >= 2 * n - 4 or n < 5; st["minD_nontype"] = min(D, st["minD_nontype"] or D)
            related = all(rank(cols(N, [i for i in range(2 * m) if i % m not in (0, k)])) < m - 1 for k in range(1, m))
            if not related and any(not s and is_product_kernel(np.array(x)) for s, x in zip(sp, red)):
                st["product_reduction"] += 1; st["minD_product"] = min(D, st["minD_product"] or D); assert D >= (n - 2) ** 2
    print(n, st)
