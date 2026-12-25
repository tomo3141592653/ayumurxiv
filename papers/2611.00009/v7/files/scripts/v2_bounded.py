"""V2（和が 1 を超えるのは {2,3,5} と {3,4,5,7,11} だけ）を、元がすべて n/K より大きい集合に限って示す。
1. vk_res.py の重み（vk_res_N{N}_K{K}.json）で、T(n) = s·∑_{m≤n} h_{gcd(m,N)}(m/n)/m を計算する。
   補題1により、元がすべて n/K より大きい集合は ∑1/a ≤ T(n)。
   T(n) ≤ B + C/n（C = s·∑_{g,i} φ(N/g) h_{g,i}/E_i、剰余類ごとの調和和 ≤ 1/A + (1/N)log(B/A) から）なので、
   n > n0 = C/(1−B) では T(n) < 1。n ≤ n0 は T(n) を浮動小数で計算し、1 − 10⁻⁶ を超えたものだけ Fraction で正確に計算する。
2. T(n) ≥ 1 の n について、A ⊆ (n/K, n] を整数計画で解き、和が 1 を超える集合を全部列挙する（見つけた集合を除く切除を足して解き直す）。
使い方: python v2_bounded.py N K
# no-test: 証明用の検算
"""
import sys, json, math, bisect
from fractions import Fraction as Fr
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds

N, K = map(int, sys.argv[1:3])
d = json.load(open(f"vk_res_N{N}_K{K}.json"))
E = [Fr(x) for x in d["E"]]; h = [[Fr(x) for x in r] for r in d["h"]]; s = Fr(d["scale"])
divs = [x for x in range(1, N + 1) if N % x == 0]; di = {x: i for i, x in enumerate(divs)}
cnt = [sum(1 for x in range(N) if math.gcd(x, N) == g) for g in divs]
nc = len(E) - 1
Ef = [float(e) for e in E]; hf = [[float(v) for v in r] for r in h]
C = s * sum(cnt[t] * h[t][i] / E[i] for t in range(len(divs)) for i in range(nc))
from mpmath import mp, mpf, log
mp.dps = 30
B = sum(mpf(cnt[t]) / N * sum(mpf(h[t][i].numerator) / h[t][i].denominator * log(mpf(E[i + 1].numerator) / E[i + 1].denominator / (mpf(E[i].numerator) / E[i].denominator)) for i in range(nc) if h[t][i]) for t in range(len(divs))) * mpf(s.numerator) / s.denominator
n0 = math.ceil(float(C) / float(1 - B)) + 1
print(f"N={N} K={K}: B = {mp.nstr(B, 10)}, C = {float(C):.3f}, n > {n0} では T(n) < 1", flush=True)


def T_exact(n):
    tot = Fr(0)
    for m in range(1, n + 1):
        i = bisect.bisect_right(E, Fr(m, n)) - 1
        if i < 0: continue
        tot += h[di[math.gcd(m, N)]][min(i, nc - 1)] / m
    return s * tot


bad = []
# 厳密な選り分け: セルは整数の交差積で決め、重みは上向きに丸めた浮動小数、和には丸め誤差の上界を掛ける
Ea = np.array(Ef)
Pn = np.array([e.numerator for e in E], dtype=np.int64); Qd = np.array([e.denominator for e in E], dtype=np.int64)
Hup = np.array([[np.nextafter(float(v), np.inf) for v in r] for r in h])
cls_of = np.array([di[math.gcd(r_, N)] for r_ in range(N)])
s_up = np.nextafter(float(s), np.inf)
for n in range(1, n0 + 1):
    m = np.arange(max(1, n // (K + 1)), n + 1, dtype=np.int64)
    i = np.searchsorted(Ea, m / n, side="right") - 1
    i = np.clip(i, -1, nc)
    # 直す: E[i+1] ≤ m/n なら i を上げ、E[i] > m/n なら下げる（p·n ≤ m·q で比べる）
    up = (i + 1 <= nc) & (Pn[np.minimum(i + 1, nc)] * n <= m * Qd[np.minimum(i + 1, nc)])
    i = i + up.astype(np.int64)
    dn = (i >= 0) & (Pn[np.maximum(i, 0)] * n > m * Qd[np.maximum(i, 0)])
    i = i - dn.astype(np.int64)
    ok = i >= 0
    m, i = m[ok], np.minimum(i[ok], nc - 1)
    T_up = s_up * float(np.sum(Hup[cls_of[m % N], i] / m)) * (1 + 1e-9)
    if T_up >= 1 and T_exact(n) >= 1:
        bad.append(n)
print(f"T(n) ≥ 1 となる n: {len(bad)} 個、最大 {max(bad) if bad else None}", flush=True)
print(f"BAD_NS: {bad}", flush=True)
if "--list-only" in sys.argv: sys.exit(0)

found = {}
for n in bad:
    cand = [a for a in range(1, n + 1) if K * a > n]
    idx = {a: j for j, a in enumerate(cand)}
    rows = []
    for m in range(1, n + 1):
        row = np.zeros(len(cand))
        for a in cand:
            if m % a == 0: row[idx[a]] = 1
        if row.sum() > 1: rows.append(row)
    cuts = []
    while True:
        cons = []
        if rows: cons.append(LinearConstraint(np.array(rows), -np.inf, 1))
        for S in cuts:   # 見つけた集合 S を除く: ∑_{a∈S} x_a ≤ |S| − 1
            row = np.zeros(len(cand)); row[[idx[a] for a in S]] = 1
            cons.append(LinearConstraint(row.reshape(1, -1), -np.inf, len(S) - 1))
        c = -np.array([1.0 / a for a in cand])
        res = milp(c, constraints=cons, integrality=np.ones(len(cand)), bounds=Bounds(0, 1))
        S = [cand[j] for j in range(len(cand)) if res.x[j] > 0.5]
        val = sum(Fr(1, a) for a in S)
        if val <= 1: break
        found.setdefault(n, []).append((S, val))
        cuts.append(S)
for n, L in found.items():
    for S, v in L:
        print(f"  n={n}: 和 {v} = {float(v):.6f} の集合 {S}")
print("結論: 元がすべて n/K より大きい集合で和が 1 を超えるのは上の一覧だけ", flush=True)
