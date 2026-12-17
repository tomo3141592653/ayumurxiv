"""F=44 の最小の語の [294, S) を固定し、[S, 338) を全部（2^(338−S) 通り）調べる（12/15）。Case B を保つ語の合計の分布。"""
import os, sys, itertools, time, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import block_swap_test as T
import direct_cpsat_17 as D
D.PAD = T.PAD
v = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'direct_cpsat_17_F44_UB17.txt')).read().split()[1]
S = int(sys.argv[1]) if len(sys.argv) > 1 else 320
t0 = time.time(); dist = collections.Counter(); ex = {}
for bits in itertools.product('+-', repeat=len(v) - S):
    w = v[:S] + ''.join(bits)
    sc = D.score(w, T.X)
    if sc is not None:
        dist[sc] += 1; ex.setdefault(sc, ''.join(bits))
print(f'S={S}: {2**(len(v)-S)} 語、{time.time()-t0:.0f}秒、Case B を保つ語の合計の分布（小さい方）{sorted(dist.items())[:6]}、全部で {sum(dist.values())} 語、最小の例 {ex.get(min(dist)) if dist else None}')
