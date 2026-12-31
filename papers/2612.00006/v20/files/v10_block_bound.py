"""二段のブロック（pq の倍数、q < p ≤ √n、pq² > n）の節約の上界 L·Σ_{(p,q)} G'_s/(pq) を有限の n で出す。
G'_s = (W_4(s) + A_4(s)) − b(⌊s/2⌋)、s = ⌊2n/(pq)⌋（基礎の重み、連鎖の延長なし）。定理4と同じブロックの論法の上界。
s ≤ S の分と s > S の分に分けて出す。
使い方: python block_bound.py n1 n2 ...
# no-test: 探索用
"""
import sys, math
import numpy as np
HERE = __file__.rsplit("/", 1)[0]
z = np.load(f"{HERE}/v8_base_int64_100000.npz")
DW = 3 << 20; SU = 1 << 28
old = (SU * z["m"][4].astype(float) + z["run"][4].astype(float)) / (SU * DW)
def b(k): return 31 / 30 if k == 5 else 4699 / 4620 if k == 11 else 1.0
for n in map(int, sys.argv[1:]):
    L = math.log(n); h = math.isqrt(n)
    isp = np.ones(h + 1, bool); isp[:2] = False
    for p in range(2, int(h ** .5) + 1):
        if isp[p]: isp[p * p::p] = False
    ps = np.nonzero(isp)[0]
    small = big = 0.0; mass = 0.0
    for p in ps:
        for q in ps[ps < p]:
            if p * q * q <= n: continue
            s = (2 * n) // (p * q)
            G = max(0.0, old[s] - b(s // 2))
            mass += 1 / (p * q)
            if s <= 50: small += G / (p * q)
            else: big += G / (p * q)
    print(f"n={n}: L·Σ G'/(pq) = {L*(small+big):.5f}（s≤50: {L*small:.5f}, s>50: {L*big:.5f}）, L·Σ1/(pq) = {L*mass:.3f}")
