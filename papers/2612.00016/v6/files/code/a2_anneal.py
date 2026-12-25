"""A2（d < τ₀ < s′ < d′）で W₂ の両方の入口が払われる語の Σ_{x−5}^{x+1} c の最小を焼きなましで探す。
語 = 前の部分 W（0 から、x−1 以下、x−2 で終わる。自由に動かす）+ A2 の芯（固定）+ 登り。
芯: x−2 → x−1 → x（d の時刻）→ x−1 → x → τ₀ = x+1 → x+2 → x+1 → x（h₀）→ s′ = x−1 → W′ の谷 → x−1 → x → d′ = x+1
     → 道 → W₂（x, x−1, x−2, x−1, x, x+1, x+2 = d₂）→ x+1, x+2 → 往復 k 回 → 登り。
目的: 条件を満たさなければ罰、W₂ の払いが 2 未満なら 1 本につき 30 の罰、満たせば Σc。python3 a2_anneal.py seed iters [WV] [PATH] [K]"""
import sys, random, math, os
import cA_construct, fast_inspect
cA_construct.analyse = fast_inspect.analyse
from cA_construct import value
X = 40
MAXLEN = int(os.environ.get('MAXLEN', '300'))
WVS = [['-', '-', '+', '+'], ['-', '+', '-', '+'], ['-', '-', '-', '+', '+', '+'], ['-', '+', '-', '-', '+', '+']]
PATHS = [['-', '+', '-'], ['-', '+', '-', '+', '-'], ['-', '+', '+', '+', '-', '-', '-']]


def core(wv, path, k):
    c = ['+', '+', '-', '+']                      # x−2 → x−1 → x（d）→ x−1 → x
    c += ['+', '+', '-', '-', '-']                # τ₀ = x+1、x+2、x+1、x（h₀）、x−1 = s′
    c += wv + ['+', '+']                          # W′ の谷、x、d′ = x+1
    c += path
    c += ['-', '-', '+', '+', '+', '+'] + ['-', '+'] + ['-', '+'] * k
    return c


def score(W, C, Tl):
    hs = 0; mn = 0
    for ch in W:
        hs += 1 if ch == '+' else -1
        if hs > X - 1: return 10**6
    if hs != X - 2: return 10**6
    w = ''.join(W + C + Tl) + '+' * 12
    u, P, cnt, kind, first, T1t, T2 = fast_inspect.analyse(w)
    x = X; pen = 0
    pen += 100 * sum(1 for h in (x, x + 1, x + 2) if h not in T1t)
    pen += 100 * sum(1 for h in range(x - 7, x + 3) if h in T2)
    if pen: return 1000 + pen
    d1, d2 = T1t[x + 1], T1t[x + 2]
    tau0 = first.get(x + 2, 10**9) - 1; T1 = max(d1, tau0); t = d2 + 1
    s2 = next((s for s in range(t) if u[s] == x and P[t] - P[s] - (t - s) * x == -1), None)
    if s2 is None or s2 <= T1: return 900
    val = sum((4 if cnt[d] == 0 else (1 if cnt[d] == 1 else 0)) for d in range(len(w)) if w[d] == '-' and x - 5 <= u[d] <= x + 1)
    paid = sum(1 for d in (s2, s2 + 1) if w[d] == '-' and cnt[d] >= 1)
    return val + 30 * (2 - paid)


def mutate(W, rng):
    W = W[:]; r = rng.random()
    if r < 0.45:
        i = rng.randrange(len(W) + 1); W[i:i] = rng.choice([['-', '+'], ['+', '-']])
    elif r < 0.8 and len(W) > 2:
        i = rng.randrange(len(W) - 1)
        if W[i] != W[i + 1]: del W[i:i + 2]
    else:
        i = rng.randrange(len(W) - 1); W[i], W[i + 1] = W[i + 1], W[i]
    return W


if __name__ == '__main__':
    seed = int(sys.argv[1]); iters = int(sys.argv[2]); rng = random.Random(seed)
    wv = WVS[int(sys.argv[3])] if len(sys.argv) > 3 else rng.choice(WVS)
    path = PATHS[int(sys.argv[4])] if len(sys.argv) > 4 else rng.choice(PATHS)
    k = int(sys.argv[5]) if len(sys.argv) > 5 else rng.randint(0, 8)
    C = core(wv, path, k)
    W = ['+'] * (X - 6) + ['-', '+'] * 3 + ['+'] * 4
    Tl = ['+', '-'] * 3 + ['+'] * 3
    c = score(W, C, Tl); best = (c, W[:], Tl[:])
    for it in range(iters):
        T = max(0.1, 8.0 * (1 - it / iters))
        if rng.random() < 0.7: W2, Tl2 = mutate(W, rng), Tl
        else: W2, Tl2 = W, (mutate(Tl, rng) if len(Tl) > 2 else Tl + ['+', '-'])
        if len(W2) + len(Tl2) > MAXLEN: continue
        c2 = score(W2, C, Tl2)
        if c2 <= c or rng.random() < math.exp((c - c2) / T):
            W, Tl, c = W2, Tl2, c2
            if c < best[0]: best = (c, W[:], Tl[:])
        if it % 20000 == 0: print('途中', it, '最小', best[0], flush=True)
    v = value(''.join(best[1] + C + best[2]) + '+' * 12)
    print('種', seed, 'WV', ''.join(wv), '道', ''.join(path), 'k', k, '最小', best[0], 'value', v, ''.join(best[1])[-120:], flush=True)
