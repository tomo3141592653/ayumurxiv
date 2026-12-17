"""F=44 の最小の語の尾（[322,338) 全数）で合計 17 になる 37 本の、高さ 17 の T₁（最後の cnt≥2 の下りの時刻）と最初の到達時刻を比べる（12/15）。"""
import os, sys, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import block_swap_test as T
import direct_cpsat_17 as D
D.PAD = T.PAD
v = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'direct_cpsat_17_F44_UB17.txt')).read().split()[1]
S = 322; rows = []
for bits in itertools.product('+-', repeat=len(v) - S):
    w = v[:S] + ''.join(bits)
    if D.score(w, T.X) == 17:
        c = T.cost(w, True)
        rows.append((''.join(bits), c[1], c[2]))
print(len(rows), '本')
import collections
print('T1(15,16,17) の種類', collections.Counter(r[1] for r in rows))
print('first(16,17,18) の種類', collections.Counter(r[2] for r in rows))
