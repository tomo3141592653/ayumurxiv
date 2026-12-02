"""V2 の (II): 線形計画の解 w を有理数に丸め、条件を整数で正確に確かめる。
- 基本の重み: v2_phal_base.py の整数 m_k(b)（W = m/D_W、正確）。
- w_k(q) は線形計画の解を 2^-30 の格子に切り上げる（重みを上げても条件は悪くならない。最上段の和の条件も上げる向きでは保たれる）。
- 確かめる条件（すべて Fraction で正確に）:
  (i)  すべての d ≤ K、2 ≤ b ≤ (K+1)Q: Σ_{j=1 or 2≤j≤⌊b/2⌋} V_{dj}(⌊b/j⌋)/j ≥ 1。V = w（dj ≤ K かつ ⌊b/j⌋ ≤ Q）、それ以外は W_{β(dj)}。
       ただし素数の類（d·j = 1、すなわち d = j = 1）の基準は削りの最悪の場合として扱わない（w_1 は変数そのもの）。
  (ii) 最上段の a ≤ K: Σ_{k∈aℕ} (a/k) Σ_q (w_k(q) − W_{β(k)}(q))·L(q) ≥ 0。L(q) = log((q+1)/q) は artanh の級数で有理数の上下限に挟み、
       正の係数には下限、負の係数には上限を使う。
  (iii) w ≥ 0。
- 節約 c = −Σ_k (1/k) Σ_q (w_k(q) − ref_k(q))·log((q+1)/q) を区間で下から評価する（ref_1 は削りの最悪の場合、ほかは W）。
- 丸めた表 w（分子、分母 2^30）を v2_w_K{K}_Q{Q}.json に書き出す（付属ファイル用）。
使い方: python v2_verify.py K Q            （線形計画の解を丸めて確かめ、表を書き出す）
        python v2_verify.py K Q 表.json    （配布した表をそのまま確かめる）
# no-test: 探索用
"""
import sys, math
from fractions import Fraction as Fr
import numpy as np

K, Q = int(sys.argv[1]), int(sys.argv[2])
DW = 3 << 20
z = np.load("v2_phal_base_3000.npz")
M = [[int(x) for x in row] for row in z["m"]]
Wf = lambda k, q: Fr(M[k][q], DW)


def beta(u):
    for i, p in enumerate([2, 3, 5, 7]):
        if u % p == 0:
            return i
    return 4


G = 1 << 30
if len(sys.argv) > 3:
    # 配布した表（JSON、分子と分母）をそのまま読む。線形計画の解は使わない
    import json as _json
    tab = _json.load(open(sys.argv[3]))
    assert tab["K"] == K and tab["Q"] == Q
    G = tab["denominator"]
    w = {(k, q): Fr(tab["w_numerators"][f"{k},{q}"], G) for k in range(1, K + 1) for q in range(2, Q + 1)}
    print(f"表 {sys.argv[3]} を読んだ（分母 {G}）")
else:
    sol = np.load(f"v2_perturb_sol_phal_K{K}_Q{Q}.npz")
    wf = sol["w"]
    w = {(k, q): Fr(max(0, math.ceil(wf[k - 1, q - 2] * G - 1e-12)), G) for k in range(1, K + 1) for q in range(2, Q + 1)}  # 負の丸め誤差は 0 に
for key, v in w.items():
    assert v >= 0, key


def lg_bounds(q):
    # log((q+1)/q) = 2·artanh(t)、t = 1/(2q+1)。初めの 8 項を有理数で足したものが下限、
    # 余り Σ_{i≥8} 2t^{2i+1}/(2i+1) ≤ 2t^17/(17(1 − t²)) を足したものが上限（すべて正確な有理数）
    t = Fr(1, 2 * q + 1)
    lo = sum(2 * t ** (2 * i + 1) / (2 * i + 1) for i in range(8))
    hi = lo + 2 * t ** 17 / (17 * (1 - t * t))
    assert lo < hi
    return lo, hi


Bc = (K + 1) * Q
worst = None
for d in range(1, K + 1):
    for b in range(2, Bc + 1):
        s = Fr(0)
        touched = False
        for j in [1] + list(range(2, b // 2 + 1)):
            q = b // j
            kk = d * j
            if kk <= K and q <= Q:
                s += w[(kk, q)] / j; touched = True
            else:
                s += Wf(beta(kk), q) / j if q <= 3000 else 0
        if touched:
            ntouched = globals().get("ntouched", 0) + 1; globals()["ntouched"] = ntouched
            slack = s - 1
            if worst is None or slack < worst[0]:
                worst = (slack, d, b)
            assert slack >= 0, (d, b, float(slack))
print(f"(i) 替えた項を含む (d, b) の組 {ntouched} 個")
print(f"(i) (d, b) = (1, 2) の行は w_1(2) ≥ 1: 分子 {w[(1, 2)] * G}（分母 {G}）、余裕 {float(w[(1, 2)] - 1):.4e}")
print(f"(i) a = dp の条件: すべて満たす（最小の余裕 {float(worst[0]):.3e}、d = {worst[1]}、b = {worst[2]}）")
for a in range(2, K + 1):
    if beta(a) != 4:
        continue
    tot = Fr(0)
    for k in range(a, K + 1, a):
        for q in range(2, Q + 1):
            coef = Fr(a, k) * (w[(k, q)] - Wf(beta(k), q))
            lo, hi = lg_bounds(q)
            tot += coef * (lo if coef >= 0 else hi)
    assert tot >= 0, (a, float(tot))
    print(f"(ii) 最上段の a = {a}: 和の下限 {float(tot):.3e} ≥ 0")
saving_lo = Fr(0)
for k in range(1, K + 1):
    for q in range(2, Q + 1):
        ref = Wf(beta(k), q) - (Fr(31 * (DW // 2048), DW) if (k == 1 and q <= 7) else 0)
        delta = w[(k, q)] - ref
        lo, hi = lg_bounds(q)
        # 節約 = −Σ delta·L/k の下限: delta > 0 には L の上限、delta < 0 には L の下限
        saving_lo -= delta * (hi if delta > 0 else lo) / k
print(f"節約 c の下限（×1/log n）: {float(saving_lo):.6f}")
import json
if len(sys.argv) <= 3:
  json.dump({"denominator": G, "K": K, "Q": Q, "w_numerators": {f"{k},{q}": int(w[(k, q)] * G) for k in range(1, K + 1) for q in range(2, Q + 1)}},
          open(f"v2_w_K{K}_Q{Q}.json", "w"), indent=0)
print(f"節約 c の下限（正確な有理数）: {saving_lo}  ≈ {float(saving_lo):.9f}")
