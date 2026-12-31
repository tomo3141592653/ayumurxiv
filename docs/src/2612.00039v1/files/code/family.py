"""The lattices L(A,B,C) of Section 2, built from the definition and compared with the enumeration.

usage: python family.py [labelled output for n=4] [labelled output for n=5]

1. For n = 4,...,8, random choices of classes, frames, signs and |A|,|B| <= 4, C = +-1: the explicit basis is
   isotropic, det(R R^t) equals formula (7), the lattice is the boundary kernel of the glued manifold (Proposition 10).
2. All lattices of the family with (2n-3)^2 <= H^2 <= (2n-3)^2+4 are listed for n = 4, 5, 6 and counted
   (as subspaces, by reduced row echelon form).
3. If the outputs of labelled_enum are given, the two SETS of lattices are compared for n = 4, 5.
"""
import itertools, random, sys
from fractions import Fraction as Fr
from collections import Counter

def rref(M):
    M = [[Fr(x) for x in r] for r in M]; piv = 0
    for c in range(len(M[0])):
        p = next((i for i in range(piv, len(M)) if M[i][c] != 0), None)
        if p is None: continue
        M[piv], M[p] = M[p], M[piv]; a = M[piv][c]; M[piv] = [x / a for x in M[piv]]
        for i in range(len(M)):
            if i != piv and M[i][c] != 0:
                f = M[i][c]; M[i] = [x - f * y for x, y in zip(M[i], M[piv])]
        piv += 1
        if piv == len(M): break
    return tuple(tuple(r) for r in M[:piv])

def det(M):
    M = [[Fr(x) for x in r] for r in M]; d = Fr(1); n = len(M)
    for c in range(n):
        p = next((i for i in range(c, n) if M[i][c] != 0), None)
        if p is None: return 0
        if p != c: M[c], M[p] = M[p], M[c]; d = -d
        d *= M[c][c]
        for i in range(c + 1, n):
            f = M[i][c] / M[c][c]
            if f: M[i] = [x - f * y for x, y in zip(M[i], M[c])]
    assert d.denominator == 1
    return int(d)

def frames(n, fr):
    """(u_j, v_j) = (e_j, f_j) if fr[j] = 0, (f_j, -e_j) if fr[j] = 1; coordinates (e_1..e_n, f_1..f_n)"""
    u, v = [], []
    for j in range(n):
        x, y = [0] * (2 * n), [0] * (2 * n)
        if fr[j] == 0: x[j] = 1; y[n + j] = 1
        else: x[n + j] = 1; y[j] = -1
        u.append(x); v.append(y)
    return u, v

def comb(terms, n):
    out = [0] * (2 * n)
    for c, w in terms:
        for i in range(2 * n): out[i] += c * w[i]
    return out

def basis(n, a, b, fr, h, A, B, C):
    u, v = frames(n, fr); a0, b0 = a[0], b[0]
    R = [comb([(h[j], u[j]) for j in a] + [(A * h[a0], v[a0]), (C * h[b0], v[b0])], n),
         comb([(h[j], u[j]) for j in b] + [(C * h[a0], v[a0]), (B * h[b0], v[b0])], n)]
    for c in (a, b):
        R += [comb([(h[c[0]], v[c[0]]), (-h[k], v[k])], n) for k in c[1:]]
    return R

def gram_det(R): return det([[sum(x * y for x, y in zip(r, s)) for s in R] for r in R])
def isotropic(R, n): return all(sum(x[j] * y[n + j] - x[n + j] * y[j] for j in range(n)) == 0 for x in R for y in R)
def height2(s, t, A, B): return (s * t + 1) ** 2 + (t * A) ** 2 + (s * B) ** 2 + (A * B - 1) ** 2 - 1

def in_boundary_kernel(R, n, a, b, fr, h, A, B, C):
    """image of every basis vector in H_1(P_a)+H_1(P_b) = <sig_j (j in a), phi_a> + <sig_j (j in b), phi_b>
    must be an integer combination of the two gluing relations; h u_j -> sig_j, h v_j -> phi"""
    u, v = frames(n, fr)
    for r in R:
        p = [h[j] * sum(x * y for x, y in zip(r, u[j])) for j in range(n)]
        q = [h[j] * sum(x * y for x, y in zip(r, v[j])) for j in range(n)]
        ga, gb = p[a[0]], p[b[0]]
        if any(p[j] != ga for j in a) or any(p[j] != gb for j in b): return False
        if sum(q[j] for j in a) != A * ga + C * gb or sum(q[j] for j in b) != C * ga + B * gb: return False
    return True

def family(n, cap):
    """all lattices with s_a = 2 (every unordered partition once), normalised signs, C = +-1, H^2 <= cap"""
    out = {}
    raw = 0
    for a in itertools.combinations(range(n), 2):
        b = tuple(j for j in range(n) if j not in a)
        if n == 4 and 0 not in a: continue
        s, t = 2, n - 2
        AB = [(A, B) for A in range(-4, 5) for B in range(-4, 5) if height2(s, t, A, B) <= cap]
        for fr in itertools.product((0, 1), repeat=n):
            for sg in itertools.product((1, -1), repeat=n - 2):
                h = [0] * n; h[a[0]] = h[b[0]] = 1
                for j, x in zip(a[1:] + b[1:], sg): h[j] = x
                for A, B in AB:
                    for C in (1, -1):
                        raw += 1
                        out[rref(basis(n, a, b, fr, h, A, B, C))] = height2(s, t, A, B)
    assert raw == len(out), "two choices of parameters gave the same lattice"
    return out

def enumerated(fn, n):
    """lattices of labelled_enum: line = k H^2 T; all 2^n exchanges of frames of the row space of (k I  T)"""
    S = {}
    for line in open(fn):
        x = list(map(int, line.split())); k, H2 = x[:2]; T = [x[2 + i * n:2 + (i + 1) * n] for i in range(n)]
        rows = [[k * (i == j) for j in range(n)] + T[i] for i in range(n)]
        for m in range(2 ** n):
            R = []
            for r in rows:
                y = r[:]
                for j in range(n):
                    if m >> j & 1: y[j], y[n + j] = -r[n + j], r[j]
                R.append(y)
            S[rref(R)] = H2
    return S

if __name__ == "__main__":
    random.seed(1)
    for n in range(4, 9):
        for _ in range(200):
            s = random.randint(2, n - 2); p = random.sample(range(n), n); a, b = sorted(p[:s]), sorted(p[s:])
            fr = [random.randint(0, 1) for _ in range(n)]; h = [random.choice((1, -1)) for _ in range(n)]
            A, B, C = random.randint(-4, 4), random.randint(-4, 4), random.choice((1, -1))
            R = basis(n, a, b, fr, h, A, B, C)
            assert isotropic(R, n) and gram_det(R) == height2(s, n - s, A, B)
            assert in_boundary_kernel(R, n, a, b, fr, h, A, B, C)
        print(f"n={n}: 200 random members: isotropic, height formula and boundary kernel agree")
    fam = {}
    for n in (4, 5, 6):
        fam[n] = family(n, (2 * n - 3) ** 2 + 4)
        print(f"n={n}: number of lattices by H^2:", dict(sorted(Counter(fam[n].values()).items())))
    for n, fn in zip((4, 5), sys.argv[1:3]):
        print(f"n={n}: family == enumeration as sets with heights:", fam[n] == enumerated(fn, n))
