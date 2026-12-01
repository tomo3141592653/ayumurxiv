"""剰余つきの重みの上界を、すべての u で条件を課して求める。
h_ρ は d = gcd(ρ, N) だけで決まる（単数倍で類を移しても問題は同じなので、最適解はそう取れる）。
条件（d | N ごと）: G_d(u) = Σ_{k≤1/u} h_{gcd(kd,N)}(ku)/k ≥ 1  （u ∈ [u_min, 1] の全切れ目の間の中点）
極限の条件: L_d = (1/N) Σ_{k mod N} I_{gcd(kd,N)} ≥ 1 + eps （I_d = ∫h_d/t）
上界 = Σ_d φ(N/d)/N · I_d。u < u_min は G_d(u) ≥ L_d − u·W_d で後から確かめる。
使い方: python refined_full.py N r J umin_div eps
# no-test: 探索用
"""
import sys, math
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix, vstack

N, r, J, udiv = map(int, sys.argv[1:5]); eps = float(sys.argv[5])
divs = [d for d in range(1, N + 1) if N % d == 0]; di = {d: i for i, d in enumerate(divs)}
E = np.array(sorted({1 / (j + 1) + (1 / j - 1 / (j + 1)) * s / r for j in range(1, J + 1) for s in range(r + 1)}))
nc = len(E) - 1; cost = np.log(E[1:] / E[:-1]); nv = len(divs) * nc
umin = E[0] / udiv
bp = set([1.0, umin])
for e in E:
    for k in range(1, int(e / umin) + 1): bp.add(e / k)
bp = np.array(sorted(v for v in bp if v >= umin))
mids = (bp[:-1] + bp[1:]) / 2
R, C, V = [], [], []
row = 0
for d in divs:
    for u in mids:
        ks = np.arange(1, int(1 / u) + 1)
        ci = np.searchsorted(E, ks * u, side="left") - 1
        ok = (ci >= 0) & (ci < nc)
        ks, ci = ks[ok], ci[ok]
        g = np.array([di[math.gcd(int(k) * d, N)] for k in ks], dtype=int)
        R.extend([row] * len(ks)); C.extend(list(g * nc + ci)); V.extend(list(1.0 / ks))
        row += 1
A = coo_matrix((V, (R, C)), shape=(row, nv)).tocsr()
# 極限の条件
Lr, Lc, Lv = [], [], []
for t, d in enumerate(divs):
    for k in range(N):
        g = di[math.gcd(k * d, N)]
        for i in range(nc): Lr.append(t); Lc.append(g * nc + i); Lv.append(cost[i] / N)
L = coo_matrix((Lv, (Lr, Lc)), shape=(len(divs), nv)).tocsr()
w = np.concatenate([np.full(nc, 0.0) + 0 for _ in divs])
obj = np.concatenate([cost * (sum(1 for x in range(N) if math.gcd(x, N) == d) / N) for d in divs])
res = linprog(obj, A_ub=-vstack([A, L]), b_ub=np.concatenate([-np.ones(row), -(1 + eps) * np.ones(len(divs))]),
              bounds=[(0, None)] * nv, method="highs")
print(f"N={N} r={r} J={J} umin=E0/{udiv} eps={eps} rows={row} nnz={A.nnz} status={res.status}  bound = {res.fun:.6f}", flush=True)
np.save(f"rfull_N{N}_r{r}_J{J}_u{udiv}.npy", res.x)
