"""証人の供給の補題の候補を乱数の語で確かめる。高さ y ごとに
 a(y) = A で払われた y からの下りの数、v(y−2) = 最後の A 払いの戻りより前に y−2 にいた時刻の数、m(y−2) = 同じく y−2 からの下りの数、
 候補1: a(y) ≤ v(y−2)、候補2: a(y) ≤ v(y−2) + m(y−2)、候補3: a(y) ≤ m(y−1) + m(y−2) + 1（v ≤ m(y−1) + m(y−2) + 1 を使う形）。"""
import random
from fast_inspect import analyse

def check(w):
    u, P, cnt, kind, first, T1t, T2 = analyse(w)
    n = len(w); bad = [0, 0, 0]
    # A の払いの戻りの時刻: 下り d が A を受けたら、その戻り（d の後で最初に u = u[d] に戻る上り）
    lastret = {}; acount = {}
    for d in range(n):
        if w[d] == '-' and 'A' in kind[d]:
            y = u[d]
            r = next(t for t in range(d + 1, n + 1) if u[t] == y)   # 戻った時刻
            acount[y] = acount.get(y, 0) + 1; lastret[y] = max(lastret.get(y, 0), r)
    for y, a in acount.items():
        R = lastret[y]
        v = sum(1 for s in range(R) if u[s] == y - 2)
        m2 = sum(1 for s in range(R) if w[s] == '-' and u[s] == y - 2)
        m1 = sum(1 for s in range(R) if w[s] == '-' and u[s] == y - 1)
        if a > v: bad[0] += 1
        if a > v + m2: bad[1] += 1
        if a > m1 + m2 + 1: bad[2] += 1
    return bad

random.seed(1); tot = [0, 0, 0]; ex = [None] * 3
for _ in range(3000):
    n = random.choice([40, 100, 200])
    w = ''.join(random.choice('+-') for _ in range(n))
    b = check(w)
    for i in range(3):
        if b[i]: tot[i] += 1; ex[i] = ex[i] or w
print('破れた語の数（候補1, 2, 3）', tot)
for i in range(3):
    if ex[i]: print(i + 1, ex[i][:120])
