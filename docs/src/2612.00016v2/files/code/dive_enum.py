"""dive_anneal の全数版: 0 から x−TOP まで登り、x−TOP 以下の谷 D（長さ ≤ L、両端 x−TOP）を全部並べ、x+3 まで登る。
D の帯（x−5..x−1）の下りの単位の最小を、x−TOP より下の面積ごとに出す。python3 dive_enum.py L [TOP]"""
import sys
from fast_inspect import analyse
X = 40
L = int(sys.argv[1]); TOP = int(sys.argv[2]) if len(sys.argv) > 2 else 2
best = {}
def rec(D, h, area):
    if len(D) > 0 and h == 0:
        w = '+' * (X - TOP) + ''.join(D) + '+' * (TOP + 3)
        u, P, cnt, kind, first, T1t, T2 = analyse(w)
        n0 = X - TOP
        c = sum((4 if cnt[i] == 0 else (1 if cnt[i] == 1 else 0)) for i in range(n0, n0 + len(D)) if w[i] == '-' and X - 5 <= u[i] <= X - 1)
        if area not in best or c < best[area][0]: best[area] = (c, ''.join(D))
    if len(D) + (-h) >= L: return
    if len(D) + (-h) + 2 <= L or True:
        if len(D) + (1 - h) <= L: rec(D + ['-'], h - 1, area + (1 - h))   # 下りて h−1（面積は x−TOP より下の深さ）
    if h < 0: rec(D + ['+'], h + 1, area + (-(h + 1)))
rec([], 0, 0)
for a in sorted(best):
    print('面積', a, '最小', best[a][0], best[a][1])
