"""Independent finite check: in the 4D box B x [0,2], B=[0,1]x[0,2]x[0,2], every closed set of area <=22
whose cuts in the 4th direction have length >=MINCUT has a lift. Enumerates via (F, G, H):
F,G = plaquette sets of B at levels 0 and 2, vertical plaquettes forced (= dF x I, dG x I),
level-1 set M = F+G+H, H a closed set of B (16). Also reports codex's filtered counts."""
import sys, itertools
from collections import defaultdict, Counter
sys.path.insert(0, sys.argv[1]); from lat import bd, lift
MINCUT = int(sys.argv[2]) if len(sys.argv) > 2 else 4
wB = (1, 2, 2); L0 = (0, 0, 0, 0)
# plaquettes of B (3D)
PB = []
for i, j in itertools.combinations(range(3), 2):
    rng = [range(wB[k]) if k in (i, j) else range(wB[k]+1) for k in range(3)]
    PB += [(x, i, j) for x in itertools.product(*rng)]
assert len(PB) == 20
EB = sorted({e for p in PB for e in bd(p, (0, 0, 0))}); eidx = {e: k for k, e in enumerate(EB)}
pbd = [sum(1 << eidx[e] for e in bd(p, (0, 0, 0))) for p in PB]
def dmask(m):
    r = 0
    for k in range(20):
        if m >> k & 1: r ^= pbd[k]
    return r
cubes = list(itertools.product(range(1), range(2), range(2)))
def cube_set(c):
    m = 0
    for k, (x, i, j) in enumerate(PB):
        kk = 3 - i - j
        if all(x[a] == c[a] for a in (i, j)) and x[kk] in (c[kk], c[kk]+1): m |= 1 << k
    return m
CB = [cube_set(c) for c in cubes]; assert all(bin(m).count('1') == 6 and dmask(m) == 0 for m in CB)
Hs = []
for sel in itertools.product((0, 1), repeat=4):
    m = 0
    for s, c in zip(sel, CB):
        if s: m ^= c
    Hs.append(m)
assert len(set(Hs)) == 16
cand = []
for m in range(1 << 20):
    d = dmask(m); a = bin(m).count('1'); b = bin(d).count('1')
    if b >= MINCUT and a + b <= 22 - (1 + MINCUT): cand.append((m, d, a, b))
print("candidate level sets", len(cand))
def to4(m, lev):
    return [((x[0], x[1], x[2], lev), i, j) for k, (x, i, j) in enumerate(PB) if m >> k & 1]
def vert(d, lev):
    out = []
    for k, (x, i) in enumerate(EB):
        if d >> k & 1: out.append(((x[0], x[1], x[2], lev), i, 3))
    return out
def othercut_bad(S):
    c = Counter()   # cut at x_k = c+1/2 meets the plaquettes spanning k with x_k = c; dirs 0,1,2 (dir 3 = dF, dG)
    for (x, i, j) in S:
        for k in (i, j):
            if k in (0, 1, 2): c[(k, x[k])] += 1
    return any(1 <= v < 6 for v in c.values())
stats = Counter(); nolift = 0; filt = Counter()
for (mF, dF, aF, bF) in cand:
    for (mG, dG, aG, bG) in cand:
        if aF + bF + aG + bG > 22: continue
        for H in Hs:
            M = mF ^ mG ^ H; area = aF + bF + aG + bG + bin(M).count('1')
            if area > 22: continue
            S = to4(mF, 0) + to4(mG, 2) + to4(M, 1) + vert(dF, 0) + vert(dG, 1)
            stats[area] += 1
            if bF >= 6 and bG >= 6 and not othercut_bad(S): filt[area] += 1
            if not lift(S, L0): nolift += 1; print("NO LIFT", area, S)
print("closed sets by area (cuts in 4th dir >= %d):" % MINCUT, sorted(stats.items()))
print("codex filter (both 4th cuts >=6, no other cut of length 1..5):", sorted(filt.items()))
print("sets without a lift:", nolift)
