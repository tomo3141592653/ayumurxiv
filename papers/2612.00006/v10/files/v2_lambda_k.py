"""段 0〜3 の Λ_k − 1 を区間演算で下から押さえる（補題 II の a | k の余裕）。
Λ_k = Σ_{j≤k} α_{k,j} Σ_q W_j(q) log((q+1)/q)、α_{k,j} = α_j（j < k）、α_{k,k} = Σ_{j≥k} α_j、α = (1/2, 1/6, 1/15, 4/105, 8/35)。
重みは v2_phal_base.py の整数（W = m/D_W）。段 0〜3 の重みは b ≤ 2845 で尽きるので、LIM = 3000 で全部入る。
使い方: python v2_lambda_k.py
# no-test: 探索用
"""
import numpy as np
from mpmath import iv
iv.dps = 40
z = np.load("v2_phal_base_3000.npz"); M = [[int(x) for x in r] for r in z["m"]]; DW = 3 << 20
alpha = [iv.mpf(1) / 2, iv.mpf(1) / 6, iv.mpf(1) / 15, iv.mpf(4) / 105, iv.mpf(8) / 35]
last = [max(b for b in range(2, 3001) if M[j][b] > 0) for j in range(4)]
print("段 0〜3 の最後の正の重みの b:", last)
for k in range(4):
    a = alpha[:k] + [sum(alpha[k:], iv.mpf(0))]
    L = iv.mpf(0)
    for j in range(k + 1):
        s = iv.mpf(0)
        for q in range(2, 3001):
            if M[j][q]:
                s += iv.mpf(M[j][q]) / DW * iv.log(iv.mpf(q + 1) / q)
        L += a[j] * s
    print(f"段 {k}: Λ_k − 1 ∈ [{float((L - 1).a):.10f}, {float((L - 1).b):.10f}]")
