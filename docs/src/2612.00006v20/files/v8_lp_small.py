"""第2節: k = 2,3,4,9,19,29,32,113 で、d ≥ 2 の被覆制約 Σ_{d|j≤k} y_j ≥ 1/d を満たし Σ y_j ≤ 1 となる y を作り、整数で確かめる。
LP（HiGHS）の解を格子 2⁻³⁰ に切り上げ、d = k..2 の順に不足を y_d に足す。判定は整数だけ。
あわせて k = 5, 11 の最適被覆（命題 4.1 と codex の例）が全制約を満たし、和が 31/30・4699/4620 になることも見る。
# no-test: 探索用
"""
from fractions import Fraction as F
import numpy as np
from scipy.optimize import linprog
G = 2 ** 30
for k in [2, 3, 4, 9, 19, 29, 32, 113]:
    A = np.array([[1.0 if j % d == 0 else 0.0 for j in range(1, k + 1)] for d in range(2, k + 1)])
    rhs = np.array([1.0 / d for d in range(2, k + 1)])
    res = linprog(np.ones(k), A_ub=-A, b_ub=-rhs, bounds=[(0, None)] * k, method="highs")
    y = [int(np.ceil(v * G)) for v in res.x]
    for d in range(k, 1, -1):
        need = -(-G // d) - sum(y[j - 1] for j in range(d, k + 1, d))
        if need > 0:
            y[d - 1] += need
    ok = all(sum(y[j - 1] for j in range(d, k + 1, d)) * d >= G for d in range(2, k + 1))
    print(f"k = {k}: LP 値 {res.fun:.9f}, 整数の総分子 {sum(y)} {'< 2^30' if sum(y) < G else '≥ 2^30'}, 被覆 {ok}")
for k, y, val in [(5, {3: F(1, 3), 4: F(1, 2), 5: F(1, 5)}, F(31, 30)),
                  (11, {6: F(1, 6), 7: F(1, 7), 8: F(1, 4), 9: F(1, 6), 10: F(1, 5), 11: F(1, 11)}, F(4699, 4620))]:
    ok = all(sum(y.get(j, 0) for j in range(d, k + 1, d)) >= F(1, d) for d in range(2, k + 1))
    print(f"k = {k}: 被覆 {ok}, 和 {sum(y.values())} = {val}: {sum(y.values()) == val}")
