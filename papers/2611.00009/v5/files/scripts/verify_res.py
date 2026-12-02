"""剰余つきの重み（refined_full.py の解）が、すべての d | N と u ∈ (0,1] で
G_d(u) = Σ_{k≤1/u} h_{gcd(kd,N)}(ku)/k ≥ 1 を満たすことを厳密に確かめ、R(x) ≤ B + o(1) の B を上から出す。
（類 c の条件は c の代わりに d = gcd(c, N) で決まる: gcd(kc, N) = gcd(kd, N)。）
- 区切り E は有理数、h は 10^-9 刻みに切り上げた有理数。
- u ≥ u1: 各 d について、変わり目 e/k（項 k が使う h_{gcd(kd,N)} が e で飛ぶもの）を Fraction で並べて更新。
  下界を 10^-18 単位の整数で持つ（足すとき切り捨て、引くとき切り上げ）。
- u < u1: 剰余類ごとの調和和 Σ_{A<k≤B, k≡s (N)} 1/k ≥ (1/N)(log(B/A) − N/A) から
  G_d(u) ≥ L_d − u·N·Σ_{g,i} h_{g,i}/E_i =: L_d − u·W。u1 = min_d (L_d − 1)/W。
使い方: python verify_res.py N r J udiv [倍率（例 1.00037）]
# no-test: 証明用の検算
"""
import sys, math
from fractions import Fraction as Fr
import numpy as np
from mpmath import mp, mpf, log as mlog

mp.dps = 40
N, r, J, udiv = map(int, sys.argv[1:5])
SCALE = Fr(sys.argv[5]) if len(sys.argv) > 5 else Fr(1)   # 重み全体に掛ける倍率（線形計画の外の u で G が 1 を割るとき）
divs = [d for d in range(1, N + 1) if N % d == 0]; di = {d: i for i, d in enumerate(divs)}
x = np.load(f"rfull_N{N}_r{r}_J{J}_u{udiv}.npy")
E = sorted({Fr(r * j + s, r * j * (j + 1)) for j in range(1, J + 1) for s in range(r + 1)})
nc = len(E) - 1
assert len(x) == len(divs) * nc
SC = 10**9
def up(v): return Fr(math.ceil(v * SC - 1e-6), SC) if v > 1e-12 else Fr(0)
h = [[max(Fr(0), up(x[t * nc + i])) * SCALE for i in range(nc)] for t in range(len(divs))]
logs = [mlog(mpf(E[i + 1].numerator) / E[i + 1].denominator / (mpf(E[i].numerator) / E[i].denominator)) for i in range(nc)]
I = [sum(mpf(h[t][i].numerator) / h[t][i].denominator * logs[i] for i in range(nc) if h[t][i]) for t in range(len(divs))]
cnt = [sum(1 for c in range(N) if math.gcd(c, N) == d) for d in divs]
B = sum(cnt[t] * I[t] for t in range(len(divs))) / N
Ld = [sum(I[di[math.gcd(k * d, N)]] for k in range(N)) / N for d in divs]
W = N * sum(h[t][i] / E[i] for t in range(len(divs)) for i in range(nc) if h[t][i])
slack = min(Ld) - 1
print(f"N={N}: bound B ≈ {mp.nstr(B, 12)}  min L_d − 1 = {mp.nstr(slack, 6)}  W = {float(W):.1f}")
assert slack > 0, "極限の条件に余裕がない"
u1 = (Fr(mp.nstr(slack, 15)) - Fr(1, 10**12)) / W
print(f"u1 = {float(u1):.3e}")
UNIT = 10**18
allok = True
for d in divs:
    ev = []
    for t in range(len(divs)):
        g = divs[t]
        ks_all = None
        for i, e in enumerate(E):
            hb = h[t][i - 1] if i >= 1 else Fr(0)
            ha = h[t][i] if i < nc else Fr(0)
            if hb == ha: continue
            for k in range(1, math.floor(e / u1) + 1):
                if math.gcd(k * d, N) == g:
                    ev.append((e / k, hb - ha, k))
    ev.sort(key=lambda z: z[0], reverse=True)
    G = 0; mn = None; at = None; i = 0
    while i < len(ev):
        v = ev[i][0]
        while i < len(ev) and ev[i][0] == v:
            _, dh, k = ev[i]; num = dh.numerator * UNIT; den = dh.denominator * k
            G = G + num // den if num >= 0 else G - ((-num + den - 1) // den)
            i += 1
        if mn is None or G < mn: mn, at = G, v
    ok = mn >= UNIT
    allok &= ok
    print(f"  d={d}: events {len(ev)}, min lower bound of G on [u1,1] = {mn / UNIT:.12f} at u={float(at):.4g}  {'OK' if ok else 'FAIL'}")
print("結論:", f"R(x) ≤ {mp.nstr(B + mpf(10)**-12, 10)} + o(1)" if allok else "条件を満たさない u がある")
