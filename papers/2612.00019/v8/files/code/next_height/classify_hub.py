"""full_enum の類（行: k H2 T）ごとに
  - 積の核か（product_kernel.is_product_kernel と classify.certificate の両方）
  - 関係のグラフ（i~k <=> L∩(U_i⊕U_k)≠0）と、ハブ（他の全部と関係するトーラス）があるか
  - ハブがあれば標準形の不変量 g, |h_j|, x_j^2=|v_j|^2, rho^2 = H^2/X^2 - g^2 (sum h_j^2/x_j^2)^2
  - 類の軌道の大きさ orb（符号つき置換と T->-T）と、最大の横断小行列式の個数 t
    この類に入る格子の個数への寄与は 2^n * orb / t（next_height.md の「数え方」）
を出す。 usage: python classify_hub.py classes.txt [--all] [--noorb]
  --all: 積の核の類も一行ずつ出す"""
import sys, itertools
from collections import defaultdict
from fractions import Fraction
from math import gcd
import numpy as np
from classify import echelon, det, lattice, read, certificate
from product_kernel import is_product_kernel

def rank(R): return echelon([list(r) for r in R], 0, len(R[0]))[1] if R else 0
def kernel(M):
    r = len(M); rows = [[int(i == j) for j in range(r)] + list(M[i]) for i in range(r)]
    e, t = echelon(rows, r, len(M[0])); return [x[:r] for x in e[t:]]
def prim(v):
    g = 0
    for x in v: g = gcd(g, x)
    return [x // g for x in v]

def relation(R, i, k):
    """generator of L∩(U_i⊕U_k) (primitive) or None; raises if rank 2"""
    n = len(R); other = [c for c in range(2 * n) if c % n not in (i, k)]
    K = kernel([[r[c] for c in other] for r in R])
    if not K: return None
    assert len(K) == 1, "rank 2: split"
    return prim([sum(c * r[col] for c, r in zip(K[0], R)) for col in range(2 * n)])

def normal_form(R, hub, rel):
    n = len(R); v = [None] * n
    for k in range(n):
        if k == hub: continue
        lam = rel[hub, k]
        a = prim([lam[hub], lam[n + hub]]); b = prim([lam[k], lam[n + k]])
        if v[hub] is None: v[hub] = a
        assert a == v[hub] or a == [-x for x in v[hub]]
        v[k] = b
    x2 = [a * a + b * b for a, b in v]
    # p_j(r) = <pi_j r, v_j>, with <e,f> = 1 ; every p(r) is a multiple of the primitive h
    P = [[r[j] * v[j][1] - r[n + j] * v[j][0] for j in range(n)] for r in R]
    nz = next(p for p in P if any(p)); h = prim(nz); assert all(h)
    piv = next(j for j in range(n) if h[j]); g = 0
    for p in P:
        t = Fraction(p[piv], h[piv]); assert t.denominator == 1 and all(t * hj == pj for hj, pj in zip(h, p))
        g = gcd(g, int(t))
    return g, [abs(z) for z in h], x2

def classes_of(rel, n):
    """relation classes; asserts that the relation is transitive"""
    cl = []
    for i in range(n):
        for c in cl:
            if rel[c[0], i] is not None: c.append(i); break
        else: cl.append([i])
    for c in cl:
        for d in cl:
            for i in c:
                for j in d:
                    if i != j: assert (rel[i, j] is not None) == (c is d), "relation not transitive"
    return sorted(len(c) for c in cl)

def case_II(R):
    """True iff the column matroid splits as C + tau(C) for a transversal C (case (II) of Section 3):
    rank(C) + rank(tau C) = n"""
    n = len(R)
    for m in range(2 ** (n - 1)):
        C = [j + n * (m >> j & 1) for j in range(n)]; tC = [j + n * (1 - (m >> j & 1)) for j in range(n)]
        p = rank([[r[c] for c in C] for r in R])
        if p + rank([[r[c] for c in tC] for r in R]) == n: return min(p, n - p)
    return 0

def orbit_size(T):
    T = np.array(T, dtype=np.int16); n = len(T)
    sg = np.array(list(itertools.product((1, -1), repeat=n)), dtype=np.int16)
    S = sg[:, :, None] * sg[:, None, :]; stab = 0
    for p in itertools.permutations(range(n)):
        X = S * T[np.ix_(p, p)]
        stab += int((X == T).all(axis=(1, 2)).sum()) + int((X == -T).all(axis=(1, 2)).sum())
    tot = 2 * 2 ** n
    for i in range(2, n + 1): tot *= i
    assert tot % stab == 0; return tot // stab

def n_max_transversal(k, T):
    n = len(T); t = 0
    for m in range(2 ** n):
        I = [i for i in range(n) if m >> i & 1]
        d = det([[T[i][j] for j in I] for i in I]) if I else 1
        if abs(d) == Fraction(k) ** len(I): t += 1
    return t

if __name__ == "__main__":
    show_all = "--all" in sys.argv; noorb = "--noorb" in sys.argv
    tab = defaultdict(lambda: [0, Fraction(0)])
    for k, h2, T in read(sys.argv[1]):
        R = lattice(k, T); n = len(R)
        ok = is_product_kernel(np.array(R)); assert ok == certificate(R)
        if ok and not show_all:
            tab[h2, "product", ""][0] += 1; continue
        rel = {}
        for i in range(n):
            for j in range(i + 1, n): rel[i, j] = rel[j, i] = relation(R, i, j)
        deg = [sum(rel[i, j] is not None for j in range(n) if j != i) for i in range(n)]
        hubs = [i for i in range(n) if deg[i] == n - 1]
        info = ""
        if hubs:
            nf = {tuple(map(tuple, map(sorted, normal_form(R, i, rel)[1:]))) + (normal_form(R, i, rel)[0],) for i in hubs}
            assert len(nf) == 1  # the invariants do not depend on the hub
            hh, xx, g = nf.pop(); assert ok == (g == 1 and set(hh) == {1})
            X2 = 1
            for z in xx: X2 *= z
            s = sum(Fraction(a * a, b) for a, b in zip(*[(lambda g_, h_, x_: (h_, x_))(*normal_form(R, hubs[0], rel))][0]))
            rho2 = Fraction(h2, X2) - g * g * s * s; assert rho2 >= 0
            info = f"g={g} |h|={list(hh)} x^2={list(xx)} rho^2={rho2}"
        kind = "product" if ok else ("hub" if hubs else "nohub")
        cs = classes_of(rel, n); assert (len(cs) == 1) == bool(hubs)
        p2 = case_II(R); typ = f"(II)p={p2}" if p2 else "(I)"
        orb = t = None; cnt = Fraction(0)
        if not noorb:
            orb = orbit_size(T); t = n_max_transversal(k, T); cnt = Fraction(2 ** n * orb, t)
        key = (h2, kind, typ + " " + (info if kind == "hub" else "classes=" + str(cs)))
        tab[key][0] += 1; tab[key][1] += cnt
        print(f"CLASS H2={h2} k={k} {kind} {typ} classes={cs} {info} orb={orb} t={t} T={T}")
    print("# H2 kind classes lattices invariants")
    for (h2, kind, info), (c, cnt) in sorted(tab.items()):
        print(f"TAB {h2} {kind} {c} {cnt} {info}")
