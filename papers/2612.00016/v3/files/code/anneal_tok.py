"""トークンの規則（tokens.py）を壊す向きの焼きなまし。目的: 最悪の高さの T(h) − e(h) を大きく、同点なら規則 1・2a の働いた回数を多く。
  python3 anneal_tok.py N iters seed first|last"""
import math, random, sys, collections
from partner import charges
import tokens


def score(w, bp):
    u, downs, cA, cB = charges(w, bp)
    cnt = collections.Counter(list(cA.values()) + list(cB.values()))
    m = collections.Counter(u[d] for d in downs)
    D2 = {u[d]: d for d, c in cnt.items() if c == 2}
    e = {h: m[h] - (1 if h in D2 else 0) for h in m}
    invA = {v: t for t, v in cA.items()}
    T = collections.Counter(); rare = 0
    for p, d in D2.items():
        t2 = invA[d] > d + 1
        if m[p] >= 5: tau = p
        elif t2: tau = p + 1; rare += 1
        elif m[p - 2] == 1 and (p - 2) in D2: tau = p - 1; rare += 3
        else: tau = p - 2
        T[tau] += 1
    worst = max([T[h] - e.get(h, 0) for h in T] or [-9])
    return worst * 1000 + rare * 10 + len(D2), worst


N, IT, seed, bp = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
random.seed(seed)
w = "".join(random.choice("+-") for _ in range(N)); cur = score(w, bp)[0]; best = (cur, w)
for k in range(IT):
    Tm = 50 * (0.1 / 50) ** (k / IT)
    b = list(w); mv = random.randrange(3)
    if mv == 0: i = random.randrange(N); b[i] = "+" if b[i] == "-" else "-"
    elif mv == 1: i = random.randrange(N - 1); b[i], b[i + 1] = b[i + 1], b[i]
    else:
        i = random.randrange(N); l = random.randint(1, 8); j = random.randrange(N)
        seg = b[i:i + l]; del b[i:i + l]; b[j:j] = seg
    b = "".join(b); v = score(b, bp)[0]
    if v >= cur or random.random() < math.exp((v - cur) / Tm):
        w, cur = b, v
        if v > best[0]: best = (v, w)
s, worst = score(best[1], bp)
print(N, seed, bp, "最悪の T−e", worst, "score", s, best[1], flush=True)
