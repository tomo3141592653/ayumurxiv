"""ハブなしの類について、トーラス j ごとに Lemma n5l2 の (alpha, beta, D) と、二つの縮約 L_f, L_e の種類
（split / product / hub / nohub）を出す。「ハブなしなら H >= 2n-3」をどこで詰めるかの材料。
usage: python step_data.py classes.txt [H2max]"""
import sys
import numpy as np
from classify import lattice, read
from check_step import gram, kernel, cols, split, reduce_, cdet, echelon
from classify_hub import relation
from product_kernel import is_product_kernel

def kind(R):
    if split(R): return "split"
    if is_product_kernel(np.array(R)): return "product"
    n = len(R)
    deg = [sum(relation(R, i, j) is not None for j in range(n) if j != i) for i in range(n)]
    return "hub" if max(deg) == n - 1 else "nohub"

cap = int(sys.argv[2]) if len(sys.argv) > 2 else 10 ** 9
for k, h2, T in read(sys.argv[1]):
    if h2 > cap: continue
    R = lattice(k, T); n = len(R)
    if is_product_kernel(np.array(R)): continue
    deg = [sum(relation(R, i, j) is not None for j in range(n) if j != i) for i in range(n)]
    if max(deg) == n - 1: continue
    out = []
    for j in range(n):
        a, b = cdet(R, j, 0), cdet(R, j, 1); A2, B2 = a[0]**2 + a[1]**2, b[0]**2 + b[1]**2
        D = (h2 - A2 - B2) // 2
        Nker = kernel([[r[j], r[j + n]] for r in R]); keep = [i for i in range(2 * n) if i % n != j]
        N = cols([[sum(c * r[i] for c, r in zip(kk, R)) for i in range(2 * n)] for kk in Nker], keep)
        red = [reduce_(R, j, 0), reduce_(R, j, 1)]
        out.append((deg[j], A2, B2, D, gram(N), kind(red[0]), gram(red[0]), kind(red[1]), gram(red[1])))
    print(f"H2={h2} k={k} n={n} maxD={max(o[3] for o in out)} minD={min(o[3] for o in out)} (n-1)(n-2)={(n-1)*(n-2)}")
    for o in sorted(set(out)): print("   deg=%d alpha=%d beta=%d D=%d covolN2=%d  L_f:%s H2=%d  L_e:%s H2=%d" % o)
