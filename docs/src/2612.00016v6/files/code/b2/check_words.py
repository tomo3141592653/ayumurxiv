"""C の採点を Python（fast_inspect）で確かめる: anneal_b2 の出力の全行について値・Q・x が一致するか。"""
from common import *
n = bad = 0; best = {}
for f in sys.argv[1:]:
    for l in open(f):
        p = l.split()
        if len(p) != 4 or not p[1].startswith("Q="): continue
        s = int(p[0]); x = int(p[2][2:]); Q = frozenset(int(a) for a in p[1][2:].split(",") if a)
        got = {(a, q, m) for a, q, m, y in pairs(p[3]) if y == x}
        n += 1; val = [a for a, q, m in got if q == Q and not m]
        if not val or (val[0] != s and s < 59): bad += 1; print("不一致", l[:80], got)
        elif val:
            k = tuple(sorted(Q))
            if k not in best or (val[0], len(p[3])) < (best[k][0], len(best[k][2])): best[k] = (val[0], x, p[3])
print("行", n, "不一致", bad)
for k in sorted(best, key=lambda k: best[k][0]): print(best[k][0], "Q=" + ",".join(map(str, k)), "x=%d" % best[k][1], best[k][2])
