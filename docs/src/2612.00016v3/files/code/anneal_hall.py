"""窓の中の下りへの1対1の割り当て（規則 W、hall.py）が破れる語を焼きなましで探す。
目的: 不足（証人のある上り − 最大マッチング）を最大に、同点なら W − D を大きく。
  python3 anneal_hall.py N iters seed rule   → 見つかった最良の語"""
import math, random, sys
from hall import eligible
from hall_long import deficiency
from wd import counts

N, IT, seed, rule = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
random.seed(seed)
def score(w):
    W, D = counts(w)
    return deficiency(eligible(w, rule)) * 100 + (W - D)
w = "".join(random.choice("+-") for _ in range(N)); cur = score(w); best = (cur, w)
for k in range(IT):
    T = 3.0 * (0.01 / 3.0) ** (k / IT)
    b = list(w); m = random.randrange(3)
    if m == 0: i = random.randrange(N); b[i] = "+" if b[i] == "-" else "-"
    elif m == 1: i = random.randrange(N - 1); b[i], b[i + 1] = b[i + 1], b[i]
    else:
        i, j = random.randrange(N), random.randrange(N); b[i], b[j] = b[j], b[i]
    b = "".join(b); v = score(b)
    if v >= cur or random.random() < math.exp((v - cur) / T):
        w, cur = b, v
        if v > best[0]: best = (v, w)
print(N, rule, seed, "不足", best[0] // 100 if best[0] >= 0 else 0, "score", best[0], counts(best[1]), best[1], flush=True)
