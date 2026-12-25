"""Q ごとの最小の語の表を作る（an1, an2, II, core の出力と手元の語を Python で採点し直す）。出力: min_words.txt"""
from common import *
best = {}; n = 0; ws = dict.fromkeys(corpus())
for f in glob.glob(os.path.join(HERE, "an*", "*.txt")):
    for l in open(f):
        p = l.split()
        if len(p) == 4 and p[1].startswith("Q="): ws[p[3]] = None
for w in ws:
    for s, Q, mid, x in pairs(w):
        if mid: continue
        n += 1; k = tuple(sorted(Q))
        if k not in best or (s, len(w)) < (best[k][0], len(best[k][2])): best[k] = (s, x, w)
        assert s >= 6, (s, Q, x, w)
with open(os.path.join(HERE, "min_words.txt"), "w") as o:
    o.write(f"# 語 {len(ws)}、組 {n}。Q = T_2 ∩ [x−6, x+2] − x ごとの Σ_(x−5)^(x+2) c′ の最小と、その語（後ろに上りを足す前）\n")
    for k in sorted(best, key=lambda k: (best[k][0], len(k), k)): o.write(f"{best[k][0]}\tQ={{{','.join(map(str, k))}}}\tx={best[k][1]}\t{best[k][2]}\n")
print(len(ws), n, len(best))
