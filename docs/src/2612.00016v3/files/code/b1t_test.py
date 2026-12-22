# (B₁) を x−1 ∈ T₁ でも時刻 ≤ T₁ = max(d_{x+1}, τ_x) で 8 取れるかをデータで見る（Type II なし [x−6, x+1]）
import sys, glob, random, collections
from partner import charges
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
        if x+1 in T1 and not any(h in T2 for h in range(x-6, x+2)):
            fx2 = next((i for i, v in enumerate(u) if v == x+2), None)
            T = max(T1[x+1], (fx2 - 1) if fx2 else 0)
            s = sum(unit[d] for d in downs if x-5 <= u[d] <= x and d <= T)
            out.append((s, x-1 in T1))
    return out
words = []
for f in glob.glob('*_words.txt'):
    words += [l.strip() for l in open(f) if l.strip() and set(l.strip()) <= set('+-')]
random.seed(3)
for _ in range(int(sys.argv[1]) if len(sys.argv) > 1 else 3000):
    words.append(''.join(random.choice('+-') for _ in range(random.choice([80, 150, 250]))))
res = [r for w in words for r in run(w)]
for flag in (False, True):
    rs = [r[0] for r in res if r[1] == flag]
    if rs: print('x−1∈T₁' if flag else 'x−1∉T₁', len(rs), '最小', min(rs), '分布', sorted(collections.Counter(min(v, 12) for v in rs).items()))
