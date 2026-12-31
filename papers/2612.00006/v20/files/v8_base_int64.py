"""v2_phal_base.py と同じ規則の基礎重み m_k(b) と run_k(b) を、int64 で b ≤ LIM まで作る（LIM = 2·10⁶ 用）。
桁: S_U·m ≤ 2^28·2^23 < 2^51、run は ONE = D_W·S_U ≈ 2^49.6 の数倍まで。int64 に収まることを assert で見る。
LIM = 3000 で v2_phal_base.py の出力と全部一致することも確かめる（--check）。
使い方: python v8_base_int64.py LIM [--check old.npz]
# no-test: 探索用
"""
import sys
import numpy as np

LIM = int(sys.argv[1])
DW = 3 << 20
SU = 1 << 28
ONE = DW * SU


def beta4(u):
    return 0 if u % 2 == 0 else 1 if u % 3 == 0 else 2 if u % 5 == 0 else 3 if u % 7 == 0 else 4


us_all = np.arange(LIM + 1)
BETA = np.full(LIM + 1, 4, dtype=np.int8)
BETA[us_all % 7 == 0] = 3
BETA[us_all % 5 == 0] = 2
BETA[us_all % 3 == 0] = 1
BETA[us_all % 2 == 0] = 0
EXTRA = {0: DW, 1: DW // 2, 2: DW // 4, 3: DW // 6}


def extra(k, b):
    if k < 4:
        return EXTRA[k] if b == 2 else 0
    return 31 * (DW // 2048) if 2 <= b <= 7 else 0


m = np.zeros((5, LIM + 1), dtype=np.int64)
runs = np.zeros((5, LIM + 1), dtype=np.int64)
umasks = {}


def scatter(diff, q, mq, mask):
    umax = LIM // q
    if umax < 2:
        return
    us = np.arange(2, umax + 1)
    us = us[mask[2: umax + 1]]
    v = (SU * mq) // us
    lo = q * us
    hi = np.minimum(LIM, (q + 1) * us - 1) + 1
    np.add.at(diff, lo, v)
    np.add.at(diff, hi, -v)


for k in range(5):
    diff = np.zeros(LIM + 2, dtype=np.int64)
    for j in range(k):
        mask = np.minimum(k, BETA) == j
        for q in np.nonzero(m[j])[0]:
            scatter(diff, int(q), int(m[j][q]), mask)
    own = np.minimum(k, BETA) == k
    run = 0
    for b in range(2, LIM + 1):
        run += int(diff[b])
        need = -((run - ONE) // SU) if run < ONE else 0
        mk = need + extra(k, b)
        m[k][b] = mk
        runs[k][b] = run
        if mk > 0:
            scatter(diff, b, mk, own)
    assert int(np.abs(diff).max()) < (1 << 62) and run < (1 << 62)
    nz = np.nonzero(m[k])[0]
    print(f"段 {k}: 最後の非零 b = {nz.max()}, 非零 {len(nz)} 個", flush=True)

if "--check" in sys.argv:
    old = np.load(sys.argv[sys.argv.index("--check") + 1])
    om = [[int(x) for x in row] for row in old["m"]]
    orun = [[int(x) for x in row] for row in old["run"]]
    L = min(LIM, len(om[0]) - 1)
    ok = all(om[k][b] == int(m[k][b]) and orun[k][b] == int(runs[k][b]) for k in range(5) for b in range(2, L + 1))
    print("v2_phal_base.py との一致:", ok, f"(b ≤ {L})")
np.savez(f"v8_base_int64_{LIM}.npz", m=m, run=runs)
