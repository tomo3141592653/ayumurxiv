"""ledger.tsv から、送り手の並び方ごとに和の最小を出す（12/22 夜の追記用）"""
import os
from collections import defaultdict
HERE = os.path.dirname(os.path.abspath(__file__)); best = {}; cnt = defaultdict(int)
for line in open(os.path.join(HERE, "ledger.tsv")):
    lo, a, b, c, w = line.rstrip("\n").split(";"); lo = int(lo); c = list(map(int, c.split(",")))
    T = set(map(int, a.split(","))) if a else set(); T2 = set(map(int, b.split(","))) if b else set()
    sm = lambda i, j: sum(c[max(0, i - lo):max(0, j - lo + 1)])
    seen = set()
    def put(k, s, x):
        if k not in seen: seen.add(k); cnt[k] += 1
        if k not in best or s < best[k][0]: best[k] = (s, x, sorted(t - x for t in T if -10 <= t - x <= 6), sorted(t - x for t in T2 if -10 <= t - x <= 6), w)
    for x in T:
        put("S", sm(x - 5, x - 1), x); L = x - 1 in T; n = [g for g in range(1, 7) if x + g in T]; g = n[0] if n else 0
        if 1 <= g <= 4:
            put("B%d%s" % (g, "L" if L else ""), sm(x - 5, x + g - 1), x)
            if not L:
                low = [k for k in (2, 3, 4, 5) if x - k in T]; put("B%d 下=%s" % (g, "x-%d" % low[0] if low else "なし"), sm(x - 5, x + g - 1), x)
                if x - 4 in T: put("B%d x-4∈S" % g, sm(x - 5, x + g - 1), x)
                if low and g == 1: put("長い B1 [x-%d-5,x]" % low[0], sm(x - low[0] - 5, x), x)
                if g == 1: put("B1 上=%s" % (n[1] if len(n) > 1 else "なし"), sm(x - 5, x), x)
        if g == 1 and len(n) > 1 and n[1] <= 4: put({2: "C", 3: "T013", 4: "T014"}[n[1]], sm(x - 5, x + n[1] - 1), x)
        if g == 1 and x + 4 in T: put("T014 間は問わない", sm(x - 5, x + 3), x)
for k in sorted(best): s, x, t, q, w = best[k]; print("%-24s 最小 %3d 語 %5d  x=%d T1-x=%s T2-x=%s 長さ%d" % (k, s, cnt[k], x, t, q, len(w)))
