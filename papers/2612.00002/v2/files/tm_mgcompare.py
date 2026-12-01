# 凝集体と「同じ外径・同じ詰まり具合の球」（煤と空気を Maxwell–Garnett で混ぜた球、Mie）を比べる
# 外径は R = sqrt(5/3)·Rg（粒の自身の大きさも含めた Rg）、詰まり具合 f = N·a³/R³
import numpy as np, miepython
from aggregate import make_aggregate
from tm_color import color, L7
m = 1.95 - 0.79j
def mg(f):
    e = m * m; return np.sqrt((1 + 2 * f * (e - 1) / (e + 2)) / (1 - f * (e - 1) / (e + 2)))
for N, Df in ((200, 2.8), (200, 1.8), (1000, 2.8), (1000, 1.8)):
    X = make_aggregate(N, Df, seed=1)
    rg = np.sqrt((X ** 2).sum(1).mean() + 0.6)  # 半径1の球の自身の寄与 3/5
    R = np.sqrt(5 / 3) * rg; f = N / R ** 3; d = 2 * R * 15
    meff = mg(f); K = []; S = []
    for l in L7:
        qe, qs, qb, g = miepython.mie(meff, np.pi * d / l); A = np.pi * d * d / 4; V = N * np.pi * 30 ** 3 / 6
        K.append(2 * (qe - qs) * A / V); S.append(0.75 * qs * (1 - g) * A / V)
    Lc = color(np.array(K), np.array(S))
    print(f"N={N} Df={Df}: 外径 {d:.0f}nm 詰まり {f:.3f} 混ぜた球の屈折率 {meff:.3f}  L* {Lc[0]:.2f} a* {Lc[1]:+.2f} b* {Lc[2]:+.2f} ΔE00 {Lc[3]:.2f}")
