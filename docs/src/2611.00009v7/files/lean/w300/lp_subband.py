"""Lean の証明書定理（細分つき）に合う重みを線形計画で探す。
重み c[z][g]：z = ⌊Q n/m⌋ ∈ [Q, QK)、g = gcd(m mod B, B) の類。
覆い: 各 z と s mod B で Σ_{j ≤ ⌊z/Q⌋} c[⌊z/j⌋][gcd(s j, B)] / j ≥ 1。
目的: Σ_z S_z log(1+1/z) / B（S_z = Σ_s c[z][g(s)]）。これが 1 以下なら、その K で H2 が Lean の定理から出る。
ここでは浮動小数の線形計画で値を見るだけ（証明には、丸めた表を Lean のカーネルで検査する）。
使い方: python lp_subband.py K B Q
# no-test: 探索用
"""
import sys, math, time
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
K, B, Q = map(int, sys.argv[1:4])
gs = sorted({math.gcd(s, B) for s in range(B)}); gi = {g: i for i, g in enumerate(gs)}; ng = len(gs)
cnt = np.array([sum(1 for s in range(B) if math.gcd(s, B) == g) for g in gs], float)
Z = list(range(Q, Q * K)); zi = {z: i for i, z in enumerate(Z)}; nv = len(Z) * ng
var = lambda z, g: zi[z] * ng + gi[g]
cost = np.zeros(nv)
for z in Z:
    for g in gs:
        cost[var(z, g)] = cnt[gi[g]] * math.log1p(1 / z) / B
R, C, V = [], [], []; row = 0
for z in Z:
    for s in range(B):
        if math.gcd(s, B) != s % B and False: pass
        acc = {}
        for j in range(1, z // Q + 1):
            k = var(z // j, math.gcd(s * j, B)); acc[k] = acc.get(k, 0) + 1 / j
        for k, v in acc.items(): R.append(row); C.append(k); V.append(-v)
        row += 1
A = coo_matrix((V, (R, C)), shape=(row, nv)).tocsr()
t = time.time()
res = linprog(cost, A_ub=A, b_ub=-np.ones(row), bounds=(0, None), method="highs")
print(f"K={K} B={B} Q={Q} vars={nv} rows={row} status={res.status} value={res.fun:.7f} ({time.time()-t:.0f}s)", flush=True)
np.save(f"sub_K{K}_B{B}_Q{Q}.npy", res.x.reshape(len(Z), ng))
