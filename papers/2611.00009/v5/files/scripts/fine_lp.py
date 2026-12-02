"""重み h（区分的に一定）で R(x) の漸近上界 ∫_0^1 h(t)/t dt を最小化する（Schinzel–Szekeres の補題1の連続版）。
条件: すべての u ∈ [u0, 1] で G(u) = Σ_{k≤1/u} h(ku)/k ≥ 1。
h の区切りは、調和数の点 1/j（j ≤ J）の間を r 等分したもの。G(u) は u について区分的に一定で、
切れ目は e/k（e は区切り、k は自然数）なので、隣り合う切れ目の中点で調べれば厳密になる。
u < u0 は別に（解析的に）扱う。使い方: python fine_lp.py J r
# no-test: 探索用
"""
import sys, math
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import lil_matrix

J, r = int(sys.argv[1]), int(sys.argv[2])
E = sorted({1 / (j + 1) + (1 / j - 1 / (j + 1)) * s / r for j in range(1, J + 1) for s in range(r + 1)})
E = np.array(E)                     # 区切り。セル i = (E[i], E[i+1]]
u0 = E[0] / float(sys.argv[3]) if len(sys.argv) > 3 else E[0]   # 条件を課す下端（3つ目の引数で E[0] より下まで）
ncell = len(E) - 1
cost = np.log(E[1:] / E[:-1])
# 切れ目 e/k を [u0, 1] で集める
bp = set()
for e in E:
    for k in range(1, int(1 / u0) + 2):
        v = e / k
        if v >= u0 - 1e-15: bp.add(v)
bp = np.array(sorted(bp))
mids = (bp[:-1] + bp[1:]) / 2
mids = mids[mids >= u0]
A = lil_matrix((len(mids), ncell))
for row, u in enumerate(mids):
    for k in range(1, int(1 / u) + 1):
        t = k * u
        i = int(np.searchsorted(E, t, side="left")) - 1   # t ∈ (E[i], E[i+1]]
        if 0 <= i < ncell: A[row, i] += 1 / k
res = linprog(cost, A_ub=-A.tocsr(), b_ub=-np.ones(len(mids)), bounds=[(0, None)] * ncell, method="highs")
print(f"J={J} r={r} cells={ncell} constraints={len(mids)} status={res.status}  ∫h/t = {res.fun:.7f}   (SS: 1.017263)")
np.save(f"fine_lp_J{J}_r{r}.npy", np.vstack([np.append(E[:-1], np.nan), np.append(res.x, np.nan)]))
