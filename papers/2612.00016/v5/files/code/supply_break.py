"""a(y) − v(y−2) と a(y) − v(y−2) − m(y−2) の最大を焼きなましで探す（supply_test の候補1・2を破りにいく）。"""
import random, math, sys
from supply_inj import charges

def gaps(w):
    n = len(w); u = [0] * (n + 1)
    for i, ch in enumerate(w): u[i + 1] = u[i] + (1 if ch == '+' else -1)
    acount = {}; lastret = {}
    for y, s, a in charges(w):
        acount[y] = acount.get(y, 0) + 1
        r = next(t for t in range(a + 1, n + 1) if u[t] == y)
        lastret[y] = max(lastret.get(y, 0), r)
    g1 = g2 = -99
    for y, A in acount.items():
        R = lastret[y]
        v = sum(1 for s in range(R) if u[s] == y - 2)
        m2 = sum(1 for s in range(R) if w[s] == '-' and u[s] == y - 2)
        g1 = max(g1, A - v); g2 = max(g2, A - v - m2)
    return g1, g2

idx = int(sys.argv[2]) if len(sys.argv) > 2 else 0
ITERS = int(sys.argv[3]) if len(sys.argv) > 3 else 60000
MAXL = int(sys.argv[4]) if len(sys.argv) > 4 else 300
random.seed(int(sys.argv[1]))
w = list(''.join(random.choice('+-') for _ in range(120))); c = gaps(''.join(w))[idx]; best = (c, w[:])
for it in range(ITERS):
    w2 = w[:]; r = random.random()
    if r < 0.5: i = random.randrange(len(w2)); w2[i] = '+' if w2[i] == '-' else '-'
    elif r < 0.75 and len(w2) < MAXL: i = random.randrange(len(w2)); w2[i:i] = random.choice([['+', '-'], ['-', '+']])
    elif len(w2) > 20: i = random.randrange(len(w2) - 1); del w2[i:i + 2]
    c2 = gaps(''.join(w2))[idx]
    if c2 >= c or random.random() < math.exp((c2 - c) / max(0.05, 2 * (1 - it / ITERS))):
        w, c = w2, c2
        if c > best[0]: best = (c, w[:])
print('候補', idx + 1, '差の最大', best[0], ''.join(best[1])[:150])
