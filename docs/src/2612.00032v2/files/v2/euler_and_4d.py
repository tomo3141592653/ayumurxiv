"""(1) Euler characteristic of the set S of Theorem 1 (plane + tube), and whether it is a surface.
(2) The 24-plaquette witness in Z^4 given by codex as a bitset."""
import sys, itertools
sys.path.insert(0, sys.argv[1]); from lat import *
from collections import defaultdict
def topo(S, L):
    S = {(canon(p[0], L), p[1], p[2]) for p in S}
    E = defaultdict(int); V = set()
    for p in S:
        for e in bd(p, L): E[e] += 1
        x, i, j = p
        for a in (0, 1):
            for b in (0, 1):
                y = x
                if a: y = shift(y, i, L)
                if b: y = shift(y, j, L)
                V.add(y)
    deg = sorted(set(E.values()))
    # vertex links: for each vertex, the graph on its incident edges (edges adjacent if they share a plaquette)
    circles = True
    inc = defaultdict(set); padj = defaultdict(list)
    for p in S:
        es = list(bd(p, L))
        for e in es:
            for v in (e[0], shift(e[0], e[1], L)): inc[v].add(e)
        x, i, j = p
        corners = {}
        for e in es:
            for v in (e[0], shift(e[0], e[1], L)): corners.setdefault(v, []).append(e)
        for v, two in corners.items(): padj[v].append(tuple(two))
    for v in V:
        g = defaultdict(set)
        for a, b in padj[v]: g[a].add(b); g[b].add(a)
        if any(len(n) != 2 for n in g.values()): circles = False; continue
        start = next(iter(g)); seen = {start}; cur = start; prev = None
        while True:
            nxt = [n for n in g[cur] if n != prev]; nxt = nxt[0]
            if nxt == start: break
            prev, cur = cur, nxt; seen.add(cur)
        if len(seen) != len(g): circles = False
    return len(V), len(E), len(S), len(V) - len(E) + len(S), deg, circles
for L in [(2,2,3),(2,3,3),(2,2,4),(3,2,3),(3,3,3),(4,3,4),(3,2,5)]:
    S = add_boundary(plane(L), tube(L), L)
    print("L=%s V=%d E=%d F=%d chi=%d link-degrees=%s vertex-links-circles=%s lift=%s" % ((L,)+topo(S, L)+(lift(S, L),)))
# (2) witness
w = (2, 2, 1, 1); L0 = (0, 0, 0, 0); P = []
for i, j in itertools.combinations(range(4), 2):
    rng = [range(w[k]) if k in (i, j) else range(w[k]+1) for k in range(4)]
    for x in itertools.product(*rng): P.append((x, i, j))
print("plaquettes in box", len(P))
bits = 0x12a824048865189c5c
S = [P[k] for k in range(len(P)) if bits >> k & 1]
cnt = defaultdict(int)
for p in S:
    for e in bd(p, L0): cnt[e] += 1
print("area", len(S), "links", len(cnt), "per-link counts", sorted(set(cnt.values())), "lift", lift(S, L0))
