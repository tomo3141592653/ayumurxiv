"""重みの目的値と、小さい u の保証に使う量を、区間演算で上下から挟む。
- 重みは各検証スクリプトと同じ規則で有理数に丸める（10^-9 刻みに切り上げ、倍率を掛ける）。
- log(E_{i+1}/E_i) は mpmath.iv（区間演算、外向き丸め）で計算する。
- 出すもの: B_N(h) の区間、L_d の区間、W（有理数）、u₁ の上限 (min L_d の下端 − 1)/W、
  有界比率の場合は C（有理数）と n₀ = C/(1 − B の上端)。
使い方:
  python cert_objective.py npy  FILE N r J [倍率]     （refined_full.py / fine_lp.py の重み。N = 1 なら fine_lp の形）
  python cert_objective.py json FILE                   （vk_res.py の重み）
# no-test: 証明用の検算
"""
import sys, math, json
from fractions import Fraction as Fr
import numpy as np
from mpmath import iv, mpf

iv.dps = 50


def ivq(q):  # 有理数を区間に
    return iv.mpf(q.numerator) / iv.mpf(q.denominator)


kind = sys.argv[1]
if kind == "npy":
    path, N, r, J = sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
    SCALE = Fr(sys.argv[6]) if len(sys.argv) > 6 else Fr(1)
    x = np.load(path)
    if N == 1 and x.ndim == 2:      # fine_lp.py の形 [区切り, 値]（verify_G.py と同じく最後の要素を落とす）
        x = x[1][:-1]
    E = sorted({Fr(r * j + s, r * j * (j + 1)) for j in range(1, J + 1) for s in range(r + 1)})
    nc = len(E) - 1
    divs = [d for d in range(1, N + 1) if N % d == 0]
    assert len(x) == len(divs) * nc, (len(x), len(divs), nc)
    SC = 10**9
    h = [[(Fr(math.ceil(v * SC - 1e-6), SC) if v > 1e-12 else Fr(0)) * SCALE for v in x[t * nc:(t + 1) * nc]] for t in range(len(divs))]
else:
    d = json.load(open(sys.argv[2]))
    N = d["N"]; E = [Fr(v) for v in d["E"]]; s = Fr(d["scale"])
    h = [[Fr(v) * s for v in row] for row in d["h"]]
    nc = len(E) - 1
    divs = [x for x in range(1, N + 1) if N % x == 0]
di = {g: i for i, g in enumerate(divs)}
cnt = [sum(1 for c in range(N) if math.gcd(c, N) == g) for g in divs]
logs = [iv.log(ivq(E[i + 1]) / ivq(E[i])) for i in range(nc)]
I = [sum((ivq(h[t][i]) * logs[i] for i in range(nc) if h[t][i]), iv.mpf(0)) for t in range(len(divs))]
B = sum((iv.mpf(cnt[t]) / N * I[t] for t in range(len(divs))), iv.mpf(0))
print(f"N={N}: B_N(h) ∈ {iv.nstr(B, 15)}")
if kind == "npy":
    Ld = [sum((I[di[math.gcd(k * dd, N)]] for k in range(N)), iv.mpf(0)) / N for dd in divs]
    W = N * sum(h[t][i] / E[i] for t in range(len(divs)) for i in range(nc) if h[t][i])
    Lmin = min(L.a for L in Ld)
    print(f"  min_d L_d ≥ {iv.nstr(iv.mpf(Lmin), 15)}   W = {float(W):.6f}（有理数）")
    print(f"  u₁ の上限 (min L_d − 1)/W ≥ {iv.nstr(((iv.mpf(Lmin) - 1) / ivq(W)).a, 15)}")
else:
    C = sum(cnt[t] * h[t][i] / E[i] for t in range(len(divs)) for i in range(nc))
    n0 = ivq(C) / (1 - iv.mpf(B.b))
    print(f"  C = {float(C):.6f}（有理数）  n₀ = C/(1 − B 上端) ≤ {iv.nstr(iv.mpf(n0.b), 12)}")
