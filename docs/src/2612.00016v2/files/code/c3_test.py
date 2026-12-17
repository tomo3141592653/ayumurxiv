# (C) のデータ: x, x+1, x+2 ∈ T₁（[x−7, x+2] に Type II なし）で Σ_{x−5}^{x+1} c と、時刻 ≤ T₁ = max(d_{x+1}, τ_x) の部分
import sys, glob, random, collections
from partner import charges
def first(u, h):
    return next((i for i, v in enumerate(u) if v == h), None)
def run(w):
    u, downs, cA, cB = charges(w, 'first')
    cnt = collections.Counter(list(cA.values()) + list(cB.values()))
    unit = {d: (4 if cnt.get(d, 0) == 0 else (1 if cnt[d] == 1 else 0)) for d in downs}
    T1 = {}; T2 = set()
    for d in downs:
        if cnt.get(d, 0) == 2:
            if d + 1 < len(w) and w[d+1] == '+': T1[u[d]] = d
            else: T2.add(u[d])
    out = []
    for x in T1:
        if x+1 in T1 and x+2 in T1 and not any(h in T2 for h in range(x-7, x+3)):
            tot = sum(unit[d] for d in downs if x-5 <= u[d] <= x+1)
            fx2 = first(u, x+2)
            T = max(T1[x+1], fx2 - 1 if fx2 is not None else 0)
            left = sum(unit[d] for d in downs if x-5 <= u[d] <= x+1 and d <= T)
            out.append((tot, left, x-1 in T1))
    return out
words = []
for f in glob.glob('*_words.txt'):
    words += [l.strip() for l in open(f) if l.strip() and set(l.strip()) <= set('+-')]
random.seed(2)
for _ in range(int(sys.argv[1]) if len(sys.argv) > 1 else 3000):
    words.append(''.join(random.choice('+-') for _ in range(random.choice([80, 150, 250]))))
res = [r for w in words for r in run(w)]
print('例', len(res))
for flag in (False, True):
    rs = [r for r in res if r[2] == flag]
    if rs: print('x−1∈T₁' if flag else 'x−1∉T₁', len(rs), '合計の最小', min(r[0] for r in rs), '時刻≤T₁ の最小', min(r[1] for r in rs))
