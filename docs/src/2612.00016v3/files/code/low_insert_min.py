"""F=44 の最小の語（合計17）の時刻 294（高さ10）に、高さ 10 から出て 10 に戻る途中 ≤9 の寄り道を全部（m≤7）挿入し、Case B を保つ語の合計の最小を見る（12/15）。"""
import os, sys, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import block_swap_test as T
import direct_cpsat_17 as D
D.PAD = T.PAD
v = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'direct_cpsat_17_F44_UB17.txt')).read().split()[1]
for m in range(1, 8):
    best = None; n = 0; nb = 0
    for s in itertools.product('+-', repeat=2 * m):
        if s[0] != '-': continue
        h = 0; ok = True
        for i, c in enumerate(s):
            h += 1 if c == '+' else -1
            if i < 2 * m - 1 and h >= 0: ok = False; break
        if not ok or h != 0: continue
        w = v[:294] + ''.join(s) + v[294:]
        n += 1
        sc = D.score(w, T.X)
        if sc is not None:
            nb += 1
            if best is None or sc < best[0]: best = (sc, ''.join(s))
    print(f'm={m}: 寄り道 {n} 本、Case B を保つ {nb} 本、合計の最小 {best}', flush=True)
