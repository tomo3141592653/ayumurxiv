"""#542 の線形緩和を (n/2, n] の行だけに畳んで解く。

元: max Σ_{2≤a≤n} x_a/a, 各 m ≤ n で Σ_{a|m, a≥2} x_a ≤ 1, x ≥ 0。
畳み方: 行 m ≤ n/2 は行 2m に含まれる（2m の約数は m の約数を全部含む）ので要らない。
a > n/2 は行 a にしか出ないので x_a = 1 − Σ_{d|a, 2≤d<a} x_d（行 a の残り）と置ける。
すると
  L_*(n) = H + max Σ_{2≤d≤n/2} c_d x_d,  行 m ∈ (n/2, n]: Σ_{d|m, 2≤d≤n/2} x_d ≤ 1,
  H = Σ_{n/2<m≤n} 1/m,  c_d = 1/d − Σ_{n/2<dk≤n} 1/(dk)。
双対: ω(m) = 1/m + e(m)（m ∈ (n/2, n]）、e ≥ 0、各 d ≤ n/2 で Σ_{d|m} e(m) ≥ c_d、min Σ e。

使い方: python lp_reduced.py n [--save] [--solver highs-ipm|highs-ds|highs]
出力: n, L_*(n), (1 − L_*(n))·log n。--save で x（主）と e（双対）を v16/sol_n{n}.npz に。
# no-test: 探索用の計算
"""
import sys, math, time
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix


def build(n):
    h = n // 2                      # 行は m = h+1..n、列は d = 2..h
    rows, cols = [], []
    cd = np.zeros(h + 1)
    for d in range(2, h + 1):
        k0 = h // d + 1
        k1 = n // d
        ms = d * np.arange(k0, k1 + 1)
        rows.append(ms - (h + 1))
        cols.append(np.full(len(ms), d - 2, dtype=np.int32))
        cd[d] = 1.0 / d - np.sum(1.0 / ms)
    rows = np.concatenate(rows).astype(np.int32)
    cols = np.concatenate(cols)
    A = csr_matrix((np.ones(len(rows)), (rows, cols)), shape=(n - h, h - 1))
    H = math.fsum(1.0 / m for m in range(h + 1, n + 1))
    return A, cd[2:], H


def solve(n, solver="highs-ipm"):
    t0 = time.time()
    A, c, H = build(n)
    res = linprog(-c, A_ub=A, b_ub=np.ones(A.shape[0]), bounds=(0, None), method=solver)
    val = H - res.fun
    return val, res, A, c, H, time.time() - t0


if __name__ == "__main__":
    n = int(sys.argv[1])
    solver = "highs-ipm"
    if "--solver" in sys.argv:
        solver = sys.argv[sys.argv.index("--solver") + 1]
    val, res, A, c, H, dt = solve(n, solver)
    print(f"n={n} L*={val:.10f} (1-L*)log n={(1 - val) * math.log(n):.6f} status={res.status} nnz={A.nnz} t={dt:.1f}s", flush=True)
    if "--save" in sys.argv:
        import os
        out = os.path.join(os.path.dirname(os.path.abspath(__file__)), f"sol_n{n}.npz")
        np.savez_compressed(out, x=res.x, e=-res.ineqlin.marginals, c=c, H=H, n=n)
