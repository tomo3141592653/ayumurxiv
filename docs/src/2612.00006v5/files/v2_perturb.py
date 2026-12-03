"""V2 の (II): 極限の摂動の線形計画（v2_theory.md §7 の具体化）。
1. mod 30 の鎖（Π = 1, 2, 6, 30）の基本の重み W_j(q) を、Phal の論文 §7 (7.3) の貪欲な規則で作る:
   W_k(b) = max(c_{k,b}, 1 + c_{k,b} − A_k(b))、A_k(b) = Σ_{u=2}^{⌊b/2⌋} W_{min(k,β(u))}(⌊b/u⌋)/u。
   段 k < 3 は b = 2 で c = 1, 1/2, 1/4（Phal の値）、ほかは 0。
2. 素数 p > √n の倍数 kp（k ≤ K）の重みを w_k(q) に替え、a = dp（d ≤ K）の条件
   Σ_j V_{dj}(⌊b/j⌋)/j ≥ 1（j = 1 と 2 ≤ j ≤ ⌊b/2⌋、V_k = w_k（k ≤ K）、それ以外は W_{β(k)}）
   をすべての 2 ≤ b ≤ Bc で課し、Σ_k (1/k) Σ_q (w_k(q) − W_{β(k)}(q)) log((q+1)/q) を最小にする。
   −最小値 = c_K が、1/log n の係数の候補。q > Q の w は W のまま（変数にしない）。
使い方: python v2_perturb.py K Q Bc [B] [30|210]
# no-test: 探索用
"""
import sys, math
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix

K, Q, Bc = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
B = int(sys.argv[4]) if len(sys.argv) > 4 else 4 * Bc
MOD = sys.argv[5] if len(sys.argv) > 5 else "30"
PR = {"30": [2, 3, 5], "210": [2, 3, 5, 7], "phal": [2, 3, 5, 7]}[MOD]
NL = len(PR) + 1
TOP = NL - 1


def beta(u):
    for i, p in enumerate(PR):
        if u % p == 0:
            return i
    return TOP


# Phal の §7: b = 2 で段 0..3 に余裕 1, 1/2, 1/4, 1/6。mod 210 では最上段（段 4）に b = 2..7 で c4 = 31/2048
CUSH = {(0, 2): 1.0, (1, 2): 0.5, (2, 2): 0.25}
if MOD == "210":
    CUSH[(3, 2)] = 1 / 6
    for bb in range(2, 8):
        CUSH[(4, bb)] = 31 / 2048
W = np.zeros((NL, B + 1))
if MOD == "phal":
    # v2_phal_base.py で作り直した Phal の整数の重み（m/D_W）をそのまま使う
    _z = np.load(f"v2_phal_base_{B}.npz")
    W = np.array([[int(x) for x in row] for row in _z["m"]], dtype=float) / (3 << 20)
betas = np.array([0, 0] + [beta(u) for u in range(2, B + 1)])
for k in (range(NL) if MOD != "phal" else []):
    for b in range(2, B + 1):
        us = np.arange(2, b // 2 + 1)
        if len(us):
            lev = np.minimum(k, betas[us])
            A = (W[lev, b // us] / us).sum()
        else:
            A = 0.0
        c = CUSH.get((k, b), 0.0)
        W[k, b] = max(c, 1 + c - A)
lam = [sum(W[k, q] * math.log((q + 1) / q) for q in range(2, B + 1)) for k in range(NL)]
_M = 1
for _p in PR:
    _M *= _p
dens = [sum(1 for r in range(1, _M + 1) if beta(r) == j) / _M for j in range(NL)]
tot = sum(d * l for d, l in zip(dens, lam))
print(f"基本の重み: Λ_k = {[round(x, 6) for x in lam]}  総和 Σα_jΛ_j = {tot:.6f}（B = {B} で打ち切り）")
lastnz = [int(np.nonzero(W[k])[0].max()) for k in range(NL)]
print(f"最後に正の重みがある b: {lastnz}")

# Phal の削りは「最小素因数 ≥ P_ℓ（≥ 5·10⁸）」の数の最上段の重み（q = 2..7）だけを最大 c4 下げる。
# この計算の中でそれに当たるのは素数 p 自身（k = 1 の類）だけで、ほかの項（dj·p、dj ≤ 10⁴ くらい）の段は基本の段のまま。
# だから k = 1 の基準の重み（目的関数の基準）だけを c4 下げる。その分は基本の条件の余裕 c4（(B2)）で賄われている。
REF1 = W[beta(1)].copy()
if MOD in ("210", "phal") and "--noshave" not in sys.argv:
    REF1[2:8] -= 31 / 2048
    print("素数の類（k = 1）の基準の重みを q = 2..7 で c4 だけ下げた（削りの最悪の場合）")
# 変数 w_k(q), k = 1..K, q = 2..Q
nq = Q - 1
idx = lambda k, q: (k - 1) * nq + (q - 2)
nv = K * nq
c = np.zeros(nv)
base_obj = 0.0
for k in range(1, K + 1):
    for q in range(2, Q + 1):
        lw = math.log((q + 1) / q) / k
        c[idx(k, q)] = lw
        base_obj += lw * (REF1[q] if k == 1 else W[beta(k), q])
R, C, V, rhs = [], [], [], []
row = 0
for d in range(1, K + 1):
    for b in range(2, Bc + 1):
        const = 0.0
        js = [1] + list(range(2, b // 2 + 1))
        nvar = 0
        for j in js:
            q = b // j
            kk = d * j
            if kk <= K and q <= Q:
                R.append(row); C.append(idx(kk, q)); V.append(-1.0 / j); nvar += 1
            else:
                const += W[beta(kk), q] / j if q <= B else 0.0
        if nvar == 0:
            continue          # 変数の入らない行は基本の条件そのもの（Phal の (B1) で成り立つ）
        rhs.append(-(1.0 + 1e-6 - const))   # 線形計画の許容誤差（約 1e-7）に負けないよう 1e-6 の余裕を課す
        row += 1
A = coo_matrix((V, (R, C)), shape=(row, nv)).tocsr()
x0 = np.array([W[beta(k), q] for k in range(1, K + 1) for q in range(2, Q + 1)])
viol = (A @ x0 - np.array(rhs)).max()
print(f"変えない重み（w = W）での条件の最大の破れ: {viol:.2e}（≤ 0 なら基本の重みはこの条件を満たす）")
# 最上段の約数を持つ k は下げない（その約数 a の条件は余裕がほぼ 0 で、kp の重みが 1/log n の密度で効く）
bounds = []
for k in range(1, K + 1):
    locked = ("--nolock" not in sys.argv) and any(k % a == 0 and beta(a) == TOP for a in range(2, k + 1))
    for q in range(2, Q + 1):
        bounds.append((W[beta(k), q], None) if locked else (0, None))
res = linprog(c, A_ub=A, b_ub=np.array(rhs), bounds=bounds, method="highs")
if res.status != 0:
    print("解けない:", res.message); sys.exit()
ck = base_obj - res.fun
print(f"K={K} Q={Q} Bc={Bc}: c_K = {ck:.4f}（素数 > √n の小さい倍数の重みを組み替えて浮く量、×1/log n）")
w = res.x.reshape(K, nq)
for k in range(1, min(K, 8) + 1):
    print(f"  k={k} β={beta(k)}: w−W (q=2..9) =", np.round(w[k - 1, :8] - W[beta(k), 2:10], 3))
# 下げた k について、k の約数 a ≥ 2 が最上段（30 と互いに素）にあると、a の条件（余裕がほぼ 0）を
# 1/log n の大きさで破りうる。下げた k と、その約数の段を出す。
print("下げた類（Σ_q (w−W) log((q+1)/q) < 0）と、最上段の約数:")
bad = 0
for k in range(1, K + 1):
    dw = sum((w[k - 1, q - 2] - W[beta(k), q]) * math.log((q + 1) / q) for q in range(2, Q + 1))
    if dw < -1e-9:
        top = [a for a in range(2, k + 1) if k % a == 0 and beta(a) == TOP]
        bad += bool(top)
        print(f"  k={k}: {dw:+.4f}  最上段の約数 {top if top else 'なし'}")
print("最上段の約数を持つ k を下げている" if bad else "下げた k はどれも最上段の約数を持たない（小さい a の条件は段 0〜2 の余裕で吸える）")
if "--save" in sys.argv:
    np.savez(f"v2_perturb_sol_{MOD}_K{K}_Q{Q}.npz", w=w, ref1=REF1[:Q + 1])
    print("解を保存した")
