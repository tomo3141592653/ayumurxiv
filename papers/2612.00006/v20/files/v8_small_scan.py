"""n ≤ N の全部で、mod 30 の双対重み（基礎重みの段 0〜3）の総和を整数で上から評価する。
重み: m ≥ 2 に v_n(m) = W_{i(m)}(⌊2n/m⌋)/m。i(m) は 2,3,5 のどれで初めて割れるか（どれでも割れなければ 3）。
2n/3 < p ≤ n の素数 p > 5 は W_3(2) = 7/6 を 1 に下げる（p を割る a ≥ 2 は p だけで、p の倍数は 2p > n なので条件は v(p)·p ≥ 1）。
lcm で分かれた A ⊆ {2..n} の逆数和は、この総和 T(n) 以下（a の倍数の集合が互いに素なので）。
各項を 1/H の格子に切り上げ、⌊2n/m⌋ = q となる n の区間 [⌈qm/2⌉, ⌈(q+1)m/2⌉) に差分配列で足す。
出力: 上界が 1 以上の n と、それより後の上界の最大値。
使い方: python v8_small_scan.py N [weights.npz]
# no-test: 探索用
"""
import sys
import numpy as np

N = int(sys.argv[1])
npz = sys.argv[2] if len(sys.argv) > 2 else "v2_phal_base_3000.npz"
DW = 3 << 20
H = 1 << 36
M = np.load(npz)["m"].astype(object)  # m[k][b] の整数（文字列から）
M = [[int(x) for x in row] for row in M]

# 段 i(m)
lev = np.full(N + 2, 3, dtype=np.int8)
idx = np.arange(N + 2)
lev[idx % 5 == 0] = 2
lev[idx % 3 == 0] = 1
lev[idx % 2 == 0] = 0

isp = np.ones(N + 1, dtype=bool)
isp[:2] = False
for p in range(2, int(N ** 0.5) + 1):
    if isp[p]:
        isp[p * p::p] = False

E = np.zeros(N + 2, dtype=np.int64)
terms = 0
for k in range(4):
    ms_k = np.nonzero(lev[: N + 1] == k)[0]
    ms_k = ms_k[ms_k >= 2]
    for q in range(2, len(M[k])):
        z = M[k][q]
        if z == 0:
            continue
        mmax = (2 * N) // q
        ms = ms_k[ms_k <= mmax]
        if len(ms) == 0:
            continue
        zs = np.full(len(ms), z, dtype=np.int64)
        if k == 3 and q == 2:
            zs[isp[ms] & (ms > 5)] -= DW // 6
        den = DW * ms
        h = (zs * H + den - 1) // den  # ⌈H·z/(D_W·m)⌉、z·H < 2^63 を下で確かめる
        assert int(zs.max()) * H < (1 << 63)
        lo = (q * ms + 1) // 2
        hi = np.minimum(N + 1, ((q + 1) * ms + 1) // 2)
        np.add.at(E, lo, h)
        np.add.at(E, hi, -h)
        terms += len(ms)
    # 段の最後の非零の引数がファイルの範囲に収まっているか
    assert max(b for b in range(len(M[k])) if M[k][b] > 0) < len(M[k]) - 10

T = np.cumsum(E)
bad = [n for n in range(2, N + 1) if T[n] >= H]
print("項の数", terms)
print("上界 ≥ 1 の n:", bad)
last = max(bad)
rest = T[last + 1: N + 1]
j = int(np.argmax(rest))
print(f"n > {last} での上界の最大: {int(rest[j])}/2^36 = {int(rest[j]) / H:.12f}（n = {last + 1 + j}）")
for n in [10**3, 10**4, 10**5, 10**6, N]:
    if n <= N:
        print(f"T({n}) ≤ {int(T[n]) / H:.9f}")
np.save(f"v8_small_T_{N}.npy", T[: N + 1])
