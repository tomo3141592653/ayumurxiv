import sys, glob, random, collections
sys.path.insert(0, './code')
from partner import charges
def check(w):
    u, downs, cA, cB = charges(w, 'first')
    cnt = collections.Counter(list(cA.values()) + list(cB.values()))
    unit = {d: (4 if cnt.get(d,0)==0 else (1 if cnt[d]==1 else 0)) for d in downs}
    d2 = [d for d in downs if cnt.get(d,0)==2]
    T1 = {}; T2 = set()
    for d in d2:
        p = u[d]
        if d+1 < len(w) and w[d+1] == '+': T1[p] = d
        else: T2.add(p)
    out = []
    for x, dx in T1.items():
        if x-1 not in T1: continue
        if any(h in T2 for h in range(x-6, x+1)): continue
        s = sum(unit[d] for d in downs if d <= dx and x-5 <= u[d] <= x-1)
        out.append((s, x, dx, T1[x-1]))
    return out
words = []
for f in glob.glob('./code/*_words.txt'):
    words += [l.strip() for l in open(f) if set(l.strip()) <= set('+-') and l.strip()]
random.seed(1)
for _ in range(3000):
    n = random.choice([60, 120, 200])
    words.append(''.join(random.choice('+-') for _ in range(n)))
mn = None; hist = collections.Counter(); ex = {}
for w in words:
    for s, x, dx, dm in check(w):
        o = 'rev' if dm > dx else 'fwd'
        hist[(o, min(s, 6))] += 1
        if s < 4: ex.setdefault(o, (w, x, dx, dm, s))
print(sorted(hist.items())); print(ex)
