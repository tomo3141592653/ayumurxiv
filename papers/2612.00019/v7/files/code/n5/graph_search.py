"""(I B) の形の格子（B は対称な整数行列、成分は -1,0,1、対角も）で、分かれない・積の核でないものの
最小の H^2 = |det(I + iB)|^2 を探す。上界を与えるだけ（全部の格子がこの形ではない）。
使い方: python graph_search.py n [上限 H^2]
"""
import itertools, sys
from collections import Counter
import numpy as np
sys.path.insert(0, "..")
from product_kernel import is_product_kernel

n = int(sys.argv[1]); cap = int(sys.argv[2]) if len(sys.argv) > 2 else 64
iu = [(i, j) for i in range(n) for j in range(i, n)]
m = len(iu)

def connected(B):
    seen = {0}; st = [0]
    while st:
        v = st.pop()
        for u in range(n):
            if u != v and B[v, u] and u not in seen:
                seen.add(u); st.append(u)
    return len(seen) == n

cnt = Counter(); ex = {}
chunk = 3 ** 9
vals = np.array([-1, 0, 1])
for start in range(0, 3 ** m, chunk):
    idx = np.arange(start, min(start + chunk, 3 ** m))
    digs = np.stack([(idx // 3 ** k) % 3 for k in range(m)], 1)
    Bs = np.zeros((len(idx), n, n))
    for k, (i, j) in enumerate(iu):
        Bs[:, i, j] = vals[digs[:, k]]; Bs[:, j, i] = vals[digs[:, k]]
    h2 = np.abs(np.linalg.det(np.eye(n) + 1j * Bs)) ** 2
    for t in np.nonzero(h2 < cap - 0.5)[0]:
        B = Bs[t].astype(int)
        if not connected(B):
            continue
        H = int(round(h2[t]))
        R = np.hstack([np.eye(n, dtype=int), B])
        ok = is_product_kernel(R)
        cnt[(H, ok)] += 1
        if not ok and H not in ex:
            ex[H] = B.tolist()
for (H, ok), c in sorted(cnt.items()):
    print(f"H^2={H} {'product' if ok else 'NOT product'}: {c}")
for H in sorted(ex)[:3]:
    print("example", H, ex[H])
