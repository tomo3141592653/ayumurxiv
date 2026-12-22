"""C の採点と Python（fast_inspect）が一致するか: anneal_b4 の出力の全行"""
from common4 import *
# C は 59 を超える値を 59 + (s−59)//20 に詰める（上限 74）
cap = lambda s: s if s <= 59 else min(74, 59 + (s - 59) // 20)
n = bad = 0
for f in sys.argv[1:]:
    for l in open(f):
        p = l.split()
        if len(p) != 4 or not p[1].startswith("Q="): continue
        Q = frozenset(int(a) for a in p[1][2:].split(",") if a); n += 1
        if (int(p[0]), Q, int(p[2][2:])) not in {(cap(s), q, x) for s, q, x in pairs4(p[3])}: bad += 1; print("不一致", l[:80])
print("行", n, "不一致", bad)
