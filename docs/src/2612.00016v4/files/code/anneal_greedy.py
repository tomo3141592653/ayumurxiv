"""最も古い未使用の下りを取る貪欲法が失敗する語を焼きなましで探す。
余裕 = 各上りを割り当てる時点で窓 [smin,t) に残っている未使用の下りの数の最小（失敗なら 0）。余裕を小さく、同点なら W−D を大きく。
  python3 anneal_greedy.py N iters seed"""
import math, random, sys
from hall import witnesses
from wd import counts


def slack(word):
    u, wit = witnesses(word)
    used = set(); m = 99
    for t in sorted(wit):
        s = min(wit[t])
        ds = [d for d in range(s, t) if word[d] == '-' and d not in used]
        m = min(m, len(ds))
        if not ds: return 0
        used.add(ds[0])
    return m


N, IT, seed = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
random.seed(seed)
def score(w):
    W, D = counts(w); return -10 * slack(w) + (W - D)
w = "".join(random.choice("+-") for _ in range(N)); cur = score(w); best = (cur, w)
for k in range(IT):
    T = 3.0 * (0.01 / 3.0) ** (k / IT)
    b = list(w); m = random.randrange(3)
    if m == 0: i = random.randrange(N); b[i] = "+" if b[i] == "-" else "-"
    elif m == 1: i = random.randrange(N - 1); b[i], b[i + 1] = b[i + 1], b[i]
    else: i, j = random.randrange(N), random.randrange(N); b[i], b[j] = b[j], b[i]
    b = "".join(b); v = score(b)
    if v >= cur or random.random() < math.exp((v - cur) / T):
        w, cur = b, v
        if v > best[0]: best = (v, w)
print(N, seed, "余裕", slack(best[1]), counts(best[1]), best[1], flush=True)
