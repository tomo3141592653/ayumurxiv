"""F=44 の最小の語（合計17）の時刻 t ≥ 294 のすべてに、長さ 2m（m≤7）の閉じた歩み（任意の形）を挿入し、Case B を保つ語の合計の最小を数える（12/15）。局所の摂動の探索で、証明ではない。"""
import os, sys, itertools, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import block_swap_test as T
import direct_cpsat_17 as D
D.PAD = T.PAD
v = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'direct_cpsat_17_F44_UB17.txt')).read().split()[1]
if len(sys.argv) > 1:   # 引数: 自由区間の語（頭 [0,294) は T.HEAD）
    v = T.HEAD + sys.argv[1]
print('語の長さ', len(v), '合計', T.cost(v), 'score', D.score(v, T.X))
walks = {m: [''.join(s) for s in itertools.product('+-', repeat=2 * m) if s.count('+') == m] for m in range(1, 8)}
t0 = time.time(); best = {}; n = 0; below = []
for m, ws in walks.items():
    for t in range(294, len(v) + 1):
        for s in ws:
            w = v[:t] + s + v[t:]
            sc = D.score(w, T.X); n += 1
            if sc is not None:
                if m not in best or sc < best[m][0]: best[m] = (sc, t, s)
                if sc < 17: below.append((sc, t, s))
    print(f'm={m}: 累計 {n} 語、{time.time()-t0:.0f}秒、Case B を保つ最小 {best.get(m)}、17 未満 {len(below)} 本', flush=True)
