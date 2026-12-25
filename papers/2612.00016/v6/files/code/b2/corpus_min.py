"""手元の語で、Q（T_2 の x からの差）ごとに (B_2) の左辺の最小を出す。 # no-test: 探索用"""
from common import *
best = {}; n = Counter()
for w, f in corpus().items():
    for s, Q, mid, x in pairs(w):
        k = (tuple(sorted(Q)), mid); n[k] += 1
        if k not in best or (s, len(w)) < best[k][:2]: best[k] = (s, len(w), f, x, w)
for k in sorted(best, key=lambda k: best[k][0]): print(k, n[k], best[k][:4])
