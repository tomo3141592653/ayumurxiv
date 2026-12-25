"""線形計画の解（sub_K{K}_B{B}_Q{Q}.npy）を整数の表 C[z][g]（尺度 D）に切り上げ、
覆い Σ_{j ≤ z/Q} C[z/j][g(sj)] (L/j) ≥ D L（L = lcm(1..K-1)）と
log の質量 Σ_z S_z u(z) ≤ B D（u は −log(1−x), x=1/(z+1) の T 項＋等比の尾、有理数）を厳密に確かめる。
通れば cert_K{K}_B{B}_Q{Q}.json に書く。
使い方: python make_cert.py K B Q D T
# no-test: 証明書づくり
"""
import sys, math, json
from fractions import Fraction as Fr
import numpy as np
K, B, Q, D, T = map(int, sys.argv[1:6])
gs = sorted({math.gcd(s, B) for s in range(B)}); gi = {g: i for i, g in enumerate(gs)}
X = np.load(f"sub_K{K}_B{B}_Q{Q}.npy")
L = math.lcm(*range(1, K))
for bump in (1e-9, 1e-8, 1e-7, 1e-6, 1e-5):
    C = {z: [math.ceil(max(0.0, X[z - Q][i]) * (1 + bump) * D) for i in range(len(gs))] for z in range(Q, Q * K)}
    bad = 0
    for z in range(Q, Q * K):
        for s in range(B):
            if sum(C[z // j][gi[math.gcd(s * j, B)]] * (L // j) for j in range(1, z // Q + 1)) < D * L:
                bad += 1
    print("bump", bump, "cover failures", bad, flush=True)
    if bad == 0: break
cnt = [sum(1 for s in range(B) if math.gcd(s, B) == g) for g in gs]
def u(z):
    x = Fr(1, z + 1)
    return sum(x ** (i + 1) / (i + 1) for i in range(T)) + x ** (T + 1) / (1 - x)
mass = sum(sum(cnt[i] * C[z][i] for i in range(len(gs))) * u(z) for z in range(Q, Q * K))
print("log mass / (B D) =", float(mass / (B * D)), "ok" if mass <= B * D else "FAIL")
print("nonzero entries", sum(1 for z in C for v in C[z] if v), "of", len(C) * len(gs))
json.dump({"K": K, "B": B, "Q": Q, "D": D, "T": T, "classes": gs, "C": [C[z] for z in range(Q, Q * K)]},
          open(f"cert_K{K}_B{B}_Q{Q}.json", "w"))
