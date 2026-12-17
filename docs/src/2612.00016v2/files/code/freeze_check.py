import sys, random
sys.path.insert(0, 'code')
from fast_inspect import analyse
x = 15
head = open('cB_word17s.txt').read().split()[0][:294]
minv = '++++--+++---+--++++-+++-+--+++--+-+-++-+--+-'
def sc(w):
    u, P, cnt, kind, first, T1t, T2 = analyse(w)
    c = sum((4 if cnt[i]==0 else 1 if cnt[i]==1 else 0) for i in range(len(w)) if w[i]=='-' and x-5<=u[i]<=x+1)
    if not all(h in T1t for h in (x, x+1, x+2)): return False, c
    d1, d2 = T1t[x+1], T1t[x+2]; tau0 = first[x+2]-1; T1 = max(d1, tau0); t = d2+1
    s2 = next((s for s in range(t) if u[s]==x and P[t]-P[s]-(t-s)*x==-1), None)
    return (s2 is not None and s2 < T1), c
random.seed(7)
n = bad = nB = 0
for trial in range(3000):
    v = list(minv)
    for _ in range(random.randint(0, 3)):
        i = random.randrange(len(v)); v[i] = '+' if v[i] == '-' else '-'
    base = head + ''.join(v) + '+' * 60
    u = analyse(base)[0]
    tau = next(i for i in range(len(u)) if u[i] == x + 4)
    wp = base[:tau] + '+' * 5
    tail = ''.join(random.choice('+-') for _ in range(random.randint(10, 200)))
    w = base[:tau] + tail + '+' * 250
    a, b = sc(wp), sc(w)
    n += 1; nB += a[0]
    if a[0] != b[0] or b[1] < a[1]:
        bad += 1; print('MISMATCH', a, b)
print(f'{n} words, {nB} in Case B, violations {bad}')
