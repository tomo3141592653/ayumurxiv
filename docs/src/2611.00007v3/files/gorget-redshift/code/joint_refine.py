"""同時探索の最小の近く: n と空気の割合は最小の値（範囲の端）に固定し、皮層と上の板を 0〜1 の 0.1 刻みで探す。格子を細かくして最小がどれだけ動くかを見る。"""
import sys, itertools, numpy as np
sys.argv = ['x', '--gorget-hi', '1000']
import joint_search as J
n600 = J.n_orig(600.0).real
BEST = {'branickii': (1.75, 1.0), 'hybrid': (1.55, 1.0), 'gularis': (1.55, 1.0)}
G = np.round(np.linspace(0, 1, 11), 2)
for sp, (n, fa) in BEST.items():
    rows = []
    for cs, pt in itertools.product(G, G):
        c = J.cents(sp, n - n600, fa, cs, pt); g, q = J.metric(sp, c)
        rows.append((g, cs, pt, q))
    b = min(rows, key=lambda r: r[0])
    print(f'{sp:9s} 細かい格子の最小 {b[0]:.3f}（皮層×{b[1]} 上の板 {b[2]}） 喉/頭頂/尾 {b[3]["gorget"]:.3f}/{b[3]["crown"]:.3f}/{b[3]["tail"]:.3f}', flush=True)
