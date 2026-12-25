"""R2.H2（K を固定、元がすべて n/K より大きい）を、剰余つきの重みで K ごとに示す。
補題1で G_d(u) ≥ 1 が要るのは u = a/n ∈ (1/K, 1] だけ（a > n/K）。このとき項は k < K だけで、
u → 0 の条件も小さい u の扱いも要らない。V_N(K) = min B_N(h) ≤ 1 なら、その K で H2 が成り立つ
（R(A) ≤ ∑_{m≤n} w(m) = B_N(h) + O(1/n)）。
h_g は区切り E（調和数の点 1/j を r 等分、j ≤ J、J ≥ K）のセルで一定。G_d は u の区分定数で、変わり目は e/k。
線形計画を中点で解いたあと、h を 10^-9 刻みの有理数に切り上げ、変わり目を Fraction で掃いて (1/K, 1] での最小を正確に出す。
最小が 1 を割れば、その逆数を掛けた上界を出す。
使い方: python vk_res.py N r K1 K2
# no-test: 証明用の検算
"""
import sys, math, bisect
from fractions import Fraction as Fr
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
from mpmath import mp, mpf, log as mlog

mp.dps = 30
N, r, K1, K2 = map(int, sys.argv[1:5])
divs = [d for d in range(1, N + 1) if N % d == 0]; di = {d: i for i, d in enumerate(divs)}; nd = len(divs)
cnt = [sum(1 for x in range(N) if math.gcd(x, N) == d) for d in divs]


def solve(K):
    J = K + 1
    Ef = sorted({Fr(r * j + s, r * j * (j + 1)) for j in range(1, J + 1) for s in range(r + 1)})
    Ef = [e for e in Ef if e >= Fr(1, K + 1)]
    E = np.array([float(e) for e in Ef]); nc = len(E) - 1
    cost = np.log(E[1:] / E[:-1])
    u0 = Fr(1, K)
    bp = {Fr(1), u0}
    for e in Ef:
        for k in range(1, K + 1):
            if e / k > u0: bp.add(e / k)
    bpl = sorted(bp)
    mids = [(bpl[i] + bpl[i + 1]) / 2 for i in range(len(bpl) - 1)]
    R, C, V = [], [], []
    row = 0
    for d in divs:
        for u in mids:
            for k in range(1, math.floor(1 / u) + 1):
                ku = k * u
                i = bisect.bisect_right(Ef, ku) - 1
                if i < 0 or i >= nc: continue
                R.append(row); C.append(di[math.gcd(k * d, N)] * nc + i); V.append(1.0 / k)
            row += 1
    A = coo_matrix((V, (R, C)), shape=(row, nd * nc)).tocsr()
    obj = np.concatenate([cost * cnt[t] / N for t in range(nd)])
    res = linprog(obj, A_ub=-A, b_ub=-np.ones(row), bounds=[(0, None)] * (nd * nc), method="highs")
    SC = 10**9
    h = [[Fr(math.ceil(v * SC - 1e-6), SC) if v > 1e-12 else Fr(0) for v in res.x[t * nc:(t + 1) * nc]] for t in range(nd)]
    # 厳密: 各 d で、u ∈ (1/K, 1] の各区間（隣り合う変わり目の間）で G_d を正確に計算
    def hval(t, x):
        ii = bisect.bisect_right(Ef, x) - 1
        if ii < 0: return Fr(0)
        return h[t][min(ii, nc - 1)]
    mn = None
    for d in divs:
        for u in mids:
            G = sum(hval(di[math.gcd(k * d, N)], k * u) / k for k in range(1, math.floor(1 / u) + 1))
            if mn is None or G < mn: mn = G
    # u = 1 ちょうど（a = n）: k = 1 だけで h(1)。区切りの右端 1 はセル nc−1 に入れて扱う
    for d in divs:
        G = h[di[d]][nc - 1]
        mn = min(mn, G)
    B = sum(mpf(cnt[t]) / N * sum(mpf(h[t][i].numerator) / h[t][i].denominator *
            mlog(mpf(Ef[i + 1].numerator) / Ef[i + 1].denominator / (mpf(Ef[i].numerator) / Ef[i].denominator))
            for i in range(nc) if h[t][i]) for t in range(nd))
    scale = max(Fr(1), 1 / mn)
    bound = B * mpf(scale.numerator) / scale.denominator
    import json
    json.dump({"N": N, "K": K, "E": [str(e) for e in Ef], "h": [[str(v) for v in row_] for row_ in h], "scale": str(scale)},
              open(f"vk_res_N{N}_K{K}.json", "w"))
    return res.fun, float(mn), bound


for K in range(K1, K2 + 1):
    lp, mn, bound = solve(K)
    print(f"N={N} r={r} K={K:3d}  LP={lp:.6f}  min G={mn:.9f}  rigorous V_N(K) ≤ {mp.nstr(bound, 9)}  {'≤1 ✓' if bound <= 1 else '>1'}", flush=True)
