"""補題 II（q ∈ T_2 ⇒ c′(q−1) + c′(q+1) ≥ 1）と、証明の途中の主張の確かめ。長さ ≤ 17 の全部の語・集めた語・無作為の語。"""
import os, sys, random, itertools
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "b3"))
from common import full, corpus
def chk(w):
    v, u, P, cn, kind, first, T1, T2, c = full(w); cp = lambda h: c[h] - 2 * ((h - 1) in T2); out = []
    for q in T2:
        a, b = cp(q - 1), cp(q + 1); d = next(i for i in range(len(v)) if v[i] == "-" and u[i] == q and cn[i] >= 2)
        ok = a + b >= 1 and a >= 0 and b >= 0
        if b == 0: ok &= u[d:d + 5] == [q, q - 1, q - 2, q - 1, q] and c[q - 1] >= 1
        out.append((ok, a + b, b == 0, (q - 2) in T2, w))
    return out
def rnd(seed):
    r = random.Random(seed); n = r.randint(30, 260); p = r.choice([.45, .5, .55, .6]); return "".join("+" if r.random() < p else "-" for _ in range(n))
def rep(name, it):
    n = bad = tight = tb = 0; m = 99
    for res in it:
        for ok, s, t, bb, w in res: n += 1; bad += not ok; tight += t; tb += t and bb; m = min(m, s)
    print("%s: Type II の高さ %d、破れ %d、c′(q+1)=0 が %d（うち q−2∈T_2 が %d）、最小の和 %s" % (name, n, bad, tight, tb, m), flush=True)
if __name__ == "__main__":
    with Pool(3) as p:
        rep("集めた語", p.imap_unordered(chk, list(corpus()), 50)); rep("無作為 12 万語", p.imap_unordered(chk, map(rnd, range(120000)), 500))
        rep("長さ 17 の全部", p.imap_unordered(chk, map("".join, itertools.product("+-", repeat=17)), 2000))
