"""集めた語全部で、弱い形の各左辺の最小と、Type II の高さ q のまわりの c′ の和の最小を出す。後ろに上りを足して払いを決める。"""
import os, sys
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "b3"))
from common import full, corpus
def one(w):
    try: v, u, P, cn, kind, first, T1, T2, c = full(w)
    except Exception as e: return {"err": (0, w)}
    r = {}
    cp = lambda h: c[h] - 2 * ((h - 1) in T2)
    sm = lambda a, b: sum(cp(h) for h in range(a, b + 1))
    def put(k, s, x):
        if k not in r or s < r[k][0]: r[k] = (s, w, x)
    for x in T1:
        put("S", sm(x - 5, x - 1), x); L = x - 1 in T1; g = next((i for i in (1, 2, 3, 4) if x + i in T1), 0)
        if g: put("B%d%s" % (g, "L" if L else ""), sm(x - 5, x + g - 1), x)
        if x + 1 in T1 and x + 2 in T1: put("C", sm(x - 5, x + 1), x)
        if x + 1 in T1 and x + 3 in T1: put("T013" + ("m" if x + 2 in T1 else ""), sm(x - 5, x + 2), x)
        if x + 1 in T1 and x + 4 in T1: put("T014" + ("m" if x + 2 in T1 or x + 3 in T1 else ""), sm(x - 5, x + 3), x)
    for q in T2:
        put("II c'(q+1)", cp(q + 1), q); put("II [q-2,q-1]+[q+1]", cp(q - 2) + cp(q - 1) + cp(q + 1), q)
        put("II [q-3,q-1]+[q+1]", sm(q - 3, q - 1) + cp(q + 1), q); put("II [q-2,q+1]", sm(q - 2, q + 1), q); put("II [q-3,q+1]", sm(q - 3, q + 1), q); put("II [q-4,q+1]", sm(q - 4, q + 1), q)
    return r
if __name__ == "__main__":
    W = list(corpus()); print("語の数", len(W)); best = {}; cnt = {}
    with Pool(3) as p:
        for r in p.imap_unordered(one, W, 50):
            for k, t in r.items():
                cnt[k] = cnt.get(k, 0) + 1
                if k not in best or t[0] < best[k][0]: best[k] = t
    for k in sorted(best): print("%-22s 最小 %3d  語 %5d  x=%s  %s" % (k, best[k][0], cnt[k], best[k][2] if len(best[k]) > 2 else "", best[k][1][:160]))
