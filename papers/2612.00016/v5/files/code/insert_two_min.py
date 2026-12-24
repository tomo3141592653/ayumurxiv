"""F=44 の最小の語（合計17）の 2 か所に、閉じた歩み（片方 m≤2、もう片方 m≤3）を同時に挿入（12/15）。Case B を保つ語の合計の最小。局所の摂動で、証明ではない。"""
import os, sys, itertools, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import block_swap_test as T
import direct_cpsat_17 as D
D.PAD = T.PAD
v = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'direct_cpsat_17_F44_UB17.txt')).read().split()[1]
def W(mm): return [''.join(s) for m in range(1, mm + 1) for s in itertools.product('+-', repeat=2 * m) if s.count('+') == m]
A, B = W(2), W(3)
n = 0; best = None; below = 0; t0 = time.time()
ts = range(294, len(v) + 1)
for t1 in ts:
    for t2 in ts:
        if t2 < t1: continue
        for a in A:
            for b in B:
                # 後ろ（t2）から先に入れて、前の位置がずれないようにする
                w = v[:t1] + a + v[t1:t2] + b + v[t2:]
                sc = D.score(w, T.X); n += 1
                if sc is not None:
                    if best is None or sc < best[0]: best = (sc, t1, a, t2, b)
                    if sc < 17: below += 1
print(f'{n} 語、{time.time()-t0:.0f}秒、Case B を保つ最小 {best}、17 未満 {below} 本')
