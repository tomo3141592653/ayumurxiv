"""F=44 の最小の語（合計17）で、≤9 の寄り道を同じ (L,B) の別形に替えたときの費用と Case B の変化（12/15）。"""
import os, sys, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import block_swap_test as T
import direct_cpsat_17 as D
D.PAD = T.PAD
word = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'direct_cpsat_17_F44_UB17.txt')).read().split()[1]
v = word
print('語の長さ', len(v), '費用', T.cost(v), 'Case B score', D.score(v, T.X))
u = [0]
for c in v: u.append(u[-1] + (1 if c == '+' else -1))
cache = {}
def alts_of(m):
    if m in cache: return cache[m]
    d = {}
    for s in itertools.product('+-', repeat=2 * m):
        if s[0] != '-': continue
        h = 0; B = 0; ok = True
        for i, c in enumerate(s):
            B -= h; h += 1 if c == '+' else -1
            if i < 2 * m - 1 and h >= 0: ok = False; break
        if ok and h == 0: d.setdefault(B, []).append(''.join(s))
    cache[m] = d; return d
segs = []; a = None
for i in range(294, len(v) + 1):
    if u[i] == 10 and a is None: a = i
    elif a is not None:
        if u[i] > 10: a = None
        elif u[i] == 10:
            if i - a >= 2 and v[a] == '-': segs.append((a, i))
            a = i
print('≤9 の寄り道', segs)
base = (T.cost(v), D.score(v, T.X))
for a, b in segs:
    m = (b - a) // 2
    if m > 8: continue
    B = sum(10 - u[i] for i in range(a, b))
    alts = [x for x in alts_of(m).get(B, []) if x != v[a:b]]
    res = {}
    for x in alts:
        w = v[:a] + x + v[b:]
        k = (T.cost(w), D.score(w, T.X)); res[k] = res.get(k, 0) + 1
    print(f'  [{a},{b}) m={m} B={B} 別形 {len(alts)} 本、(費用,score) の分布', res, '基準', base)
