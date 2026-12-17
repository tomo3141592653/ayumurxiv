"""払い先 A∪B（論文 Prop 7.2 の払い先）での分数の割り当ての比（hall.py の hall_ratio）を、焼きなましで最大にする。
  uv run --no-project --with scipy --with numpy python anneal_ab.py N iters seed"""
import math, random, sys
from hall import eligible, hall_ratio
N, IT, seed = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]); random.seed(seed)
def score(w):
    r = hall_ratio(eligible(w, "AB")); return 0 if r == float("inf") else r
w = "".join(random.choice("+-") for _ in range(N)); cur = score(w); best = (cur, w)
for k in range(IT):
    T = 0.3 * (0.003 / 0.3) ** (k / IT)
    b = list(w); m = random.randrange(3)
    if m == 0: i = random.randrange(N); b[i] = "+" if b[i] == "-" else "-"
    elif m == 1: i = random.randrange(N - 1); b[i], b[i + 1] = b[i + 1], b[i]
    else: i, j = random.randrange(N), random.randrange(N); b[i], b[j] = b[j], b[i]
    b = "".join(b); v = score(b)
    if v >= cur or random.random() < math.exp((v - cur) / T):
        w, cur = b, v
        if v > best[0]: best = (v, w)
print(N, seed, round(best[0], 4), best[1], flush=True)
