"""相棒の鎖（chains.py）の最長を焼きなましで大きくする。目的: 最長の鎖の長さ×100 + 2回払う下りの数。
  python3 anneal_chain.py N iters seed first|last"""
import math, random, sys, collections
from partner import charges


def longest(w, bp):
    u, downs, cA, cB = charges(w, bp)
    cnt = collections.Counter(list(cA.values()) + list(cB.values()))
    dbl = [d for d, c in cnt.items() if c == 2]
    best = 0
    for d in dbl:
        x, L = d, 0
        while x is not None and cnt.get(x, 0) == 2:
            p = u[x]; t1 = [t for t, y in cA.items() if y == x][0]
            es = [e for e in downs if e < t1 and u[e] == p - 2]
            x = es[-1] if es else None; L += 1
        best = max(best, L)
    return best, len(dbl)


N, IT, seed, bp = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
random.seed(seed)
sc = lambda w: (lambda r: r[0] * 100 + r[1])(longest(w, bp))
w = "".join(random.choice("+-") for _ in range(N)); cur = sc(w); best = (cur, w)
for k in range(IT):
    T = 30 * (0.1 / 30) ** (k / IT)
    b = list(w); m = random.randrange(3)
    if m == 0: i = random.randrange(N); b[i] = "+" if b[i] == "-" else "-"
    elif m == 1: i = random.randrange(N - 1); b[i], b[i + 1] = b[i + 1], b[i]
    else:
        i = random.randrange(N); l = random.randint(1, 6); j = random.randrange(N)
        seg = b[i:i + l]; del b[i:i + l]; b[j:j] = seg
    b = "".join(b); v = sc(b)
    if v >= cur or random.random() < math.exp((v - cur) / T):
        w, cur = b, v
        if v > best[0]: best = (v, w)
print(N, seed, bp, "最長の鎖", best[0] // 100, "2回払う下り", best[0] % 100, best[1], flush=True)
