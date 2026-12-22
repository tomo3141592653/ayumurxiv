"""予想 E′ の乱択検査: 連続三つ x, x+1, x+2 ∈ T₁（D₂ が三つ）で τ₀ < d₁ のとき、f_{x+2} の一歩（e = τ₀+1）は下りで、払われない。
python3 e_prime_test.py seed 語の数"""
import random, sys, fast_inspect
random.seed(int(sys.argv[1])); N = int(sys.argv[2]); st = {'u': 0, 'A': 0, 'other': 0, 'up': 0}; bad = []
for _ in range(N):
    n = random.randint(80, 400); pu = random.choice([0.5, 0.52, 0.55, 0.58])
    w = ''.join('+' if random.random() < pu else '-' for _ in range(n))
    u, P, cnt, kind, first, T1t, T2 = fast_inspect.analyse(w)
    D2 = {}
    for d in range(n):
        if w[d] == '-' and cnt[d] >= 2 and d + 1 < n and w[d + 1] == '+': D2.setdefault(u[d], d)
    for x in [h for h in D2 if h + 1 in D2 and h + 2 in D2]:
        d0, d1 = D2[x], D2[x + 1]
        f2 = next((t for t in range(n + 1) if u[t] == x + 2), None)
        if f2 is None or not (f2 - 1 > d0 and d1 > f2 - 1) or f2 >= n: continue
        if w[f2] != '-': st['up'] += 1; bad.append((w, x)); continue
        c = cnt[f2]; st['u' if c == 0 else ('A' if c == 1 else 'other')] += 1
        if c: bad.append((w, x))
print(st, '反例', len(bad)); [print(b) for b in bad[:3]]
