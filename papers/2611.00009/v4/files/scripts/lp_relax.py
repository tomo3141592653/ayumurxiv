"""元の問題の線形緩和: max Σ y_a/a  s.t. 各 m ≤ n で Σ_{a|m} y_a ≤ 1、0 ≤ y ≤ 1（a ≥ 2、または a > n/K）。
重みの方法の、N → ∞ での限界の目安。使い方: python lp_relax.py K n1 n2 ...（K=0 なら制限なし）
# no-test: 探索用
"""
import sys
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
K = int(sys.argv[1])
for n in map(int, sys.argv[2:]):
    lo = 2 if K == 0 else n // K + 1
    vs = np.arange(max(lo, 2), n + 1)
    R, C = [], []
    for j, a in enumerate(vs):
        ms = np.arange(a, n + 1, a); R.extend(ms - 1); C.extend([j] * len(ms))
    A = coo_matrix((np.ones(len(R)), (R, C)), shape=(n, len(vs))).tocsr()
    res = linprog(-1.0 / vs, A_ub=A, b_ub=np.ones(n), bounds=[(0, 1)] * len(vs), method="highs")
    print(f"K={K} n={n}  LP relaxation = {-res.fun:.6f}", flush=True)
