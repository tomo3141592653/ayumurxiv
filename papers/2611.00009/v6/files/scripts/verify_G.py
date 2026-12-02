"""重み h（fine_lp.py の解を有理数に丸めたもの）が、すべての u ∈ (0,1] で
G(u) = Σ_{k≤1/u} h(ku)/k ≥ 1 を満たすことを厳密に確かめ、R(x) ≤ c + o(1) の c = ∫h/t を上から出す。

- 区切り E は有理数 (rj+s)/(rj(j+1))。セルは (E_i, E_{i+1}]（右閉）、t > 1 では h = 0。
- h_i は LP の解を 10^-9 刻みで切り上げた有理数。
- u ≥ u1: G の変わり目 e/k（e は h が飛ぶ区切り）を Fraction で正確に並べ、u を 1 から下げながら更新する。
  G の下界を 10^-18 単位の整数で持つ（足すとき切り捨て、引くとき切り上げ）ので、常に 真の G ≥ 持っている値。
- u < u1: Σ_{A<k≤B} 1/k ≥ log(B/A) − 1/A から G(u) ≥ c − u·Σ h_i/E_i。
使い方: python verify_G.py fine_lp_J60_r16.npy J r
# no-test: 証明用の検算
"""
import sys, math
from fractions import Fraction as Fr
import numpy as np
from mpmath import mp, mpf, log as mlog

mp.dps = 40
path, J, r = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
d = np.load(path)
Ef, hf = d[0][:-1], d[1][:-1]
E = sorted({Fr(r * j + s, r * j * (j + 1)) for j in range(1, J + 1) for s in range(r + 1)})
assert len(E) == len(Ef) + 1, (len(E), len(Ef))
assert max(abs(float(E[i]) - Ef[i]) for i in range(len(Ef))) < 1e-12
SC = 10**9
hq = [Fr(math.ceil(max(x, 0.0) * SC - 1e-6), SC) if x > 1e-12 else Fr(0) for x in hf]  # 10^-9 刻みに丸め（下の差は h が増える向き）
hq = [max(Fr(0), v) for v in hq]
# 丸めで h が LP 解より小さくなっていないか（小さいと条件が崩れうる）
for v, x in zip(hq, hf):
    assert float(v) >= x - 1e-15 or x <= 1e-12
ncell = len(hq)
# c = Σ h_i log(E_{i+1}/E_i)（40桁で計算し、10^-12 を足して上界にする）
c = sum(mpf(h.numerator) / h.denominator * mlog(mpf(E[i + 1].numerator) / E[i + 1].denominator
                                                 / (mpf(E[i].numerator) / E[i].denominator)) for i, h in enumerate(hq) if h)
c_up = c + mpf(10) ** -12
W = sum(h / E[i] for i, h in enumerate(hq) if h)     # Σ h_i/E_i（正確）
u1 = (Fr(str(mp.nstr(c - 1, 15))) - Fr(1, 10**12)) / W   # u ≤ u1 なら c − uW ≥ 1（c−1 は下に丸め）
print(f"cells={ncell} nonzero={sum(1 for h in hq if h)}  c ≈ {mp.nstr(c, 12)}  W = {float(W):.3f}  u1 = {float(u1):.3e}")
# 変わり目: 区切り e で h_below ≠ h_above のもの（e = 1 では h_above = 0）
UNIT = 10**18
events = []
for i, e in enumerate(E):
    hb = hq[i - 1] if i >= 1 else Fr(0)          # セル (E_{i-1}, E_i]
    ha = hq[i] if i < ncell else Fr(0)            # セル (E_i, E_{i+1}]
    if hb == ha: continue
    kmax = math.floor(e / u1)
    for k in range(1, kmax + 1):
        events.append((e / k, hb - ha, k))        # u が e/k を下に越えると、項 k が上のセルから下のセルへ
print("events", len(events))
events.sort(key=lambda t: t[0], reverse=True)
G = 0   # 下界（UNIT 単位の整数）
minG = None; argmin = None
i = 0
while i < len(events):
    v = events[i][0]
    while i < len(events) and events[i][0] == v:
        _, dh, k = events[i]
        num = dh.numerator * UNIT
        den = dh.denominator * k
        if num >= 0: G += num // den              # 足す: 切り捨て
        else: G -= -((num) // den) if False else (-num + den - 1) // den  # 引く: 切り上げ
        i += 1
    if minG is None or G < minG: minG, argmin = G, v
print(f"min over u∈[u1,1] of lower bound on G = {minG / UNIT:.12f} at u = {float(argmin):.6g}")
ok = minG >= UNIT
print("G(u) ≥ 1 on [u1, 1]:", ok, "  (u < u1 は解析的評価で ≥ 1)")
print(f"結論: R(x) ≤ {mp.nstr(c_up, 10)} + o(1)" if ok else "結論: 条件が満たされない u がある")
