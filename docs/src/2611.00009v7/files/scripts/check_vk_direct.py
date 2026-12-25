"""vk_res.py が保存した重みについて、実際の n と a（n/K < a ≤ n）で ∑_{k≤n/a} w(ka) ≥ 1/a を有理数で直接確かめる。
w(m) = s·h_{gcd(m,N)}(m/n)/m（s は倍率）。あわせて T(n) = ∑_{m≤n} w(m) を出す。
使い方: python check_vk_direct.py N K n1 n2
# no-test: 検算
"""
import sys, json, math, bisect
from fractions import Fraction as Fr
N, K, n1, n2 = map(int, sys.argv[1:5])
d = json.load(open(f"vk_res_N{N}_K{K}.json"))
E = [Fr(x) for x in d["E"]]; h = [[Fr(x) for x in r] for r in d["h"]]; s = Fr(d["scale"])
divs = [x for x in range(1, N + 1) if N % x == 0]; di = {x: i for i, x in enumerate(divs)}
nc = len(E) - 1
def hv(g, t):
    i = bisect.bisect_right(E, t) - 1
    return Fr(0) if i < 0 else h[di[g]][min(i, nc - 1)]
worst = None
for n in range(n1, n2 + 1):
    w = [Fr(0)] + [s * hv(math.gcd(m, N), Fr(m, n)) / m for m in range(1, n + 1)]
    for a in range(n // K + 1, n + 1):
        if K * a <= n: continue
        lhs = sum(w[k * a] for k in range(1, n // a + 1))
        r = lhs * a
        if worst is None or r < worst[0]: worst = (r, n, a)
print(f"N={N} K={K} n∈[{n1},{n2}]: min a·∑w(ka) = {float(worst[0]):.9f} at n={worst[1]}, a={worst[2]}  {'OK' if worst[0] >= 1 else 'FAIL'}")
