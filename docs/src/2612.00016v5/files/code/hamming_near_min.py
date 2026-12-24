"""F=44 の最小の語（合計17）の自由区間（時刻 294〜337）を最大 k か所反転した語を全部評価し、Case B を保つ語の合計の分布を見る（12/15）。"""
import os, sys, itertools, time, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import block_swap_test as T
import direct_cpsat_17 as D
D.PAD = T.PAD
v = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'direct_cpsat_17_F44_UB17.txt')).read().split()[1]
K = int(sys.argv[1]) if len(sys.argv) > 1 else 3
idx = range(294, len(v)); t0 = time.time(); dist = collections.Counter(); n = 0; mins = []
for k in range(1, K + 1):
    for pos in itertools.combinations(idx, k):
        l = list(v)
        for p in pos: l[p] = '+' if l[p] == '-' else '-'
        w = ''.join(l); sc = D.score(w, T.X); n += 1
        if sc is not None:
            dist[sc] += 1
            if sc <= 17: mins.append((sc, pos))
    print(f'k≤{k}: {n} 語、{time.time()-t0:.0f}秒、分布（小さい方）{sorted(dist.items())[:5]}、17 以下 {len(mins)} 本', flush=True)
print(mins[:10])
