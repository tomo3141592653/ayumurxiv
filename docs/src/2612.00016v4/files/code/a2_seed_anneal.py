"""a2_build で組んだ「W₂ 両払い」の語を出発点に、a2_anneal の採点（帯の単位の合計 + 両払いでなければ罰）で焼きなます。
(C) の 16 を割る語があるかを見る。python3 a2_seed_anneal.py WV seed iters"""
import sys, random, math
from a2_anneal import core, WVS, PATHS, X, score, mutate
wvs, seed, iters = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
rng = random.Random(seed)
wv = next(w for w in WVS if ''.join(w) == wvs); path = next(p for p in PATHS if ''.join(p) == '-+++---')
C = core(wv, path, 0)
K0, K1 = ('-----++-+-+++-+++', '------++-+++++') if wvs == '--++' else ('-----++-+-+++-+++', '------+-++++++')
W = list('+' * (X - 3) + K0 + K1 + '--++')
Tl = []
c = score(W, C, Tl); best = (c, W[:], Tl[:]); print('出発', c, flush=True)
for it in range(iters):
    T = max(0.1, 6.0 * (1 - it / iters))
    if rng.random() < 0.8: W2, Tl2 = mutate(W, rng), Tl
    else: W2, Tl2 = W, (mutate(Tl, rng) if len(Tl) > 2 else Tl + rng.choice([['+', '-'], ['-', '+']]))
    if len(W2) + len(Tl2) > 420: continue
    c2 = score(W2, C, Tl2)
    if c2 <= c or rng.random() < math.exp((c - c2) / T):
        W, Tl, c = W2, Tl2, c2
        if c < best[0]: best = (c, W[:], Tl[:])
    if it % 50000 == 0: print('途中', it, '今', c, '最小', best[0], flush=True)
print('WV', wvs, 'seed', seed, '最小', best[0], 'W', ''.join(best[1]), 'Tl', ''.join(best[2]), flush=True)
