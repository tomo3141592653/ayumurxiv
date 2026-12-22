"""Phal の mod 210 の基本の重みを、論文 §7 (7.3) と Cert.lean の buildLevelSweep の規則どおりに整数で作り直す。
外のコードは動かさない。定義を読んで、同じ規則を自分で書いた。
  D_W = 3·2^20、S_U = 2^28、ONE = D_W·S_U。重みは W_k(b) = m_k(b)/D_W（m は整数）。
  段 k の掃き出し: run(b) = Σ（すでに決まった重み (q, m_j(q)) と、⌊b/u⌋ = q となる u ≥ 2 で min(k, β(u)) = j のもの）⌊S_U·m_j(q)/u⌋。
  need = ⌈(ONE − run)/S_U⌉（run < ONE のとき、それ以外は 0）、m_k(b) = need + extra(k, b)。
  extra: 段 0..3 は b = 2 で D_W·(1, 1/2, 1/4, 1/6)（整数除算）、段 4 は 2 ≤ b ≤ 7 で 31·(D_W/2048)。
段 k の重みは b の小さい順に決まり、b ≤ LIM の値は LIM の取り方によらない（Phal の lim_k まで同じ値）。
出力: v2_phal_base_LIM.npz（m[k][b] の整数、run[k][b]）
使い方: python v2_phal_base.py LIM
# no-test: 探索用
"""
import sys
import numpy as np

LIM = int(sys.argv[1])
DW = 3 << 20
SU = 1 << 28
ONE = DW * SU


def beta4(m):
    if m % 2 == 0:
        return 0
    if m % 3 == 0:
        return 1
    if m % 5 == 0:
        return 2
    if m % 7 == 0:
        return 3
    return 4


BETA = np.array([0] + [beta4(u) for u in range(1, LIM + 1)], dtype=np.int64)


def extra(k, b):
    if k == 0 and b == 2:
        return DW
    if k == 1 and b == 2:
        return DW // 2
    if k == 2 and b == 2:
        return DW // 4
    if k == 3 and b == 2:
        return DW // 6
    if k == 4 and 2 <= b <= 7:
        return 31 * (DW // 2048)
    return 0


def scatter(diff, q, mq, umask):
    """重み (q, mq) を、u ≥ 2 で umask[u] が真のものについて、b ∈ [q·u, (q+1)u − 1] に ⌊S_U·mq/u⌋ を足す。"""
    umax = LIM // q
    if umax < 2:
        return
    us = np.arange(2, umax + 1)
    us = us[umask[us]]
    v = (SU * mq) // us                       # Python の int にしないと桁あふれするので object で
    lo = q * us
    hi = np.minimum(LIM, (q + 1) * us - 1) + 1
    np.add.at(diff, lo, v)
    np.add.at(diff, hi, -v)


m = np.zeros((5, LIM + 1), dtype=object)
runs = np.zeros((5, LIM + 1), dtype=object)
for k in range(5):
    diff = np.zeros(LIM + 2, dtype=object)
    for j in range(k):
        umask = np.minimum(k, BETA) == j
        for q in range(2, LIM + 1):
            if m[j][q] > 0:
                scatter(diff, q, int(m[j][q]), umask)
    own = np.minimum(k, BETA) == k
    run = 0
    for b in range(2, LIM + 1):
        run += diff[b]
        need = -((run - ONE) // SU) if run < ONE else 0     # ⌈(ONE − run)/SU⌉
        mk = need + extra(k, b)
        assert mk * SU + run >= ONE + extra(k, b) * SU
        m[k][b] = mk
        runs[k][b] = run
        if mk > 0:
            scatter(diff, b, int(mk), own)
    lb = max([b for b in range(2, LIM + 1) if m[k][b] > 0] or [0])
    nnz = sum(1 for b in range(2, LIM + 1) if m[k][b] > 0)
    print(f"段 {k}: 最後に正の重みがある b = {lb}（LIM = {LIM} の範囲）、正の重み {nnz} 個、W_k(2..7) = {[round(int(m[k][b]) / DW, 6) for b in range(2, 8)]}")
np.savez(f"v2_phal_base_{LIM}.npz", m=np.array(m.astype(str)), run=np.array(runs.astype(str)))
