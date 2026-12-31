"""「おとなしい」主問題: 中ほどの a ∈ (Q, n/K] は x_a = t·Λ(a)（t は一つの変数）に固定し、
a ≤ Q と a > n/K だけを自由にした線形緩和。行は m ∈ (n/2, n] だけで足りる（lp_reduced.py の畳み方）。
K を大きくすると全部自由の LP に近づく。使い方: python lp_tame.py n K Q
# no-test: 探索用の計算
"""
import sys, math, time
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix

def run(n, K, Q):
    h = n // 2; lo = n // K            # 自由: a ≤ Q, a > lo
    lam = np.zeros(n + 1)
    sieve = np.ones(n + 1, bool); sieve[:2] = False
    for p in range(2, n + 1):
        if sieve[p]:
            sieve[2 * p::p] = False
            q = p
            while q <= n:
                lam[q] = math.log(p); q *= p
    free = [a for a in range(2, n + 1) if a <= Q or a > lo]
    idx = {a: j for j, a in enumerate(free)}
    nv = len(free) + 1                 # 最後の列が t
    rows, cols, vals = [], [], []
    for a in free:
        k0 = h // a + 1; k1 = n // a
        if k1 >= k0:
            ms = a * np.arange(k0, k1 + 1)
            rows.append(ms - (h + 1)); cols.append(np.full(len(ms), idx[a])); vals.append(np.ones(len(ms)))
    # t の列: 行 m に Σ_{a|m, a 中ほど} Λ(a)
    tcol = np.zeros(n - h)
    cobj = 0.0
    for a in range(Q + 1, lo + 1):
        if lam[a] > 0:
            k0 = h // a + 1; k1 = n // a
            tcol[a * np.arange(k0, k1 + 1) - (h + 1)] += lam[a]
            cobj += lam[a] / a
    nzr = np.nonzero(tcol)[0]
    rows.append(nzr); cols.append(np.full(len(nzr), nv - 1)); vals.append(tcol[nzr])
    A = csr_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), shape=(n - h, nv))
    c = np.array([1.0 / a for a in free] + [cobj])
    res = linprog(-c, A_ub=A, b_ub=np.ones(n - h), bounds=(0, None), method="highs-ipm")
    return -res.fun, res.x[-1], res

if __name__ == "__main__":
    n, K, Q = map(int, sys.argv[1:4])
    t0 = time.time()
    v, t, res = run(n, K, Q)
    L = math.log(n)
    print(f"n={n} K={K} Q={Q} value={v:.8f} s=(1-v)L={(1 - v) * L:.5f} t·L={t * L:.5f} time={time.time() - t0:.0f}s", flush=True)
