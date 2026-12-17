"""draft §6.2 Proposition 6.1 の検算: T_2 ∩ [x−6, x−2] が空の送り手 x で Σ_{x−5}^{x−1} c ≥ 3、
と場合 (c) k=1 の各枝の主張（e_0 が B なら c(x−1) ≥ 2、A なら c(x−4) ≥ 1）を乱択の語で確かめる。"""
import sys, random, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fast_inspect import analyse
from collections import Counter

def unit(k): return 4 if k == 0 else (1 if k == 1 else 0)

def check(w, stats):
    u, P, cnt, kind, first, T1t, T2 = analyse(w)
    n = len(w)
    c = Counter()
    for i in range(n):
        if w[i] == '-': c[u[i]] += unit(cnt[i])
    for x, d in T1t.items():
        if any(h in T2 for h in range(x - 6, x - 1)): continue
        S = sum(c[h] for h in range(x - 5, x))
        stats['senders'] += 1
        if S < 3: stats['FAIL_sum'] += 1; print('FAIL sum', S, x, w)
        t = d + 1; h = x - 2
        s = next(s for s in range(t) if u[s] == h and P[t] - P[s] - (t - s) * h == -1)
        # excursions below x-2 inside [s, d]
        exc = []; i = s
        while i <= d:
            if u[i] < h:
                j = i
                while u[j] < h: j += 1
                exc.append((i - 1, j, h - min(u[i:j])))   # (down time e, return time, depth)
                i = j
            else: i += 1
        depth = max(e[2] for e in exc)
        if depth == 1: stats['a'] += 1; continue
        if depth >= 3: stats['b'] += 1; continue
        e0, ret, _ = next(e for e in exc if e[2] == depth)
        k = sum(1 for i in range(e0 + 1, ret) if w[i] == '-' and u[i] == x - 3)
        if k >= 2: stats[f'c k={min(k,3)}'] += 1; continue
        kd = kind[e0]
        stats[f'c k=1 {kd or "none"}'] += 1
        if kd == 'B' and c[x - 1] < 2: stats['FAIL_B'] += 1; print('FAIL B', x, w)
        if kd == 'A' and c[x - 4] < 1: stats['FAIL_A'] += 1; print('FAIL A', x, w)
        if len(kd) > 1: stats['FAIL_e0D2'] += 1; print('FAIL e0 is D2', x, w)

if __name__ == "__main__":
    random.seed(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
    stats = Counter()
    N = int(sys.argv[2]) if len(sys.argv) > 2 else 20000
    for _ in range(N):
        n = random.randint(30, 400)
        p = random.choice([0.5, 0.5, 0.52, 0.55, 0.48])
        w = ''.join('+' if random.random() < p else '-' for _ in range(n))
        check(w, stats)
    print(dict(stats))
