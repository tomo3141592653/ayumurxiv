"""A2 の補題の確かめ: 0 から x−2 まで登り、x−2 から谷 D（x−2 以下、x−2 より下の面積 ≥ A0）を作って x+3 まで登る語で、
D の中の帯（x−5..x−1）の下りの単位（払い無し 4、一つ 1、二つ 0）の合計の最小を焼きなましで探す。I1 の 4 より大きいかを見る。
python3 dive_anneal.py A0 seed iters
"""
import sys, random, math, os
MAXLEN = int(os.environ.get('MAXLEN', '300'))   # 語の長さの上限（長くなると一回の評価が重くなり時間切れになる）
from fast_inspect import analyse

X = 40
TOP = int(__import__('os').environ.get('TOP', '2'))   # 谷の上端 x − TOP


def cost(D, A0):
    w = '+' * (X - TOP) + ''.join(D) + '+' * (TOP + 3)
    u, P, cnt, kind, first, T1t, T2 = analyse(w)
    n0 = X - TOP
    area = 0; h = X - TOP; ok = True
    for ch in D:
        h += 1 if ch == '+' else -1
        if h > X - TOP: ok = False
        area += max(0, (X - TOP) - h)
    if not ok or h != X - TOP: return 10**9, 0
    band = 0
    for i in range(n0, n0 + len(D)):
        if w[i] == '-' and X - 5 <= u[i] <= X - 1:
            band += 4 if cnt[i] == 0 else (1 if cnt[i] == 1 else 0)
    return band + 3 * max(0, A0 - area), area


def mutate(D, rng):
    D = D[:]
    r = rng.random()
    if r < 0.4:
        i = rng.randrange(len(D) + 1); D[i:i] = ['-', '+']
    elif r < 0.7 and len(D) > 2:
        i = rng.randrange(len(D) - 1)
        if D[i] == '-' and D[i + 1] == '+': del D[i:i + 2]
        elif D[i] == '+' and D[i + 1] == '-': del D[i:i + 2]
    else:
        i = rng.randrange(len(D) - 1); D[i], D[i + 1] = D[i + 1], D[i]
    return D


if __name__ == '__main__':
    A0 = int(sys.argv[1]); seed = int(sys.argv[2]); iters = int(sys.argv[3])
    rng = random.Random(seed)
    dep = int(math.isqrt(A0)) + 1
    D = ['-'] * dep + ['+'] * dep
    c, a = cost(D, A0); best = (c, a, D)
    T = 3.0
    for it in range(iters):
        D2 = mutate(D, rng)
        if len(D2) > MAXLEN: continue
        c2, a2 = cost(D2, A0)
        if c2 <= c or rng.random() < math.exp((c - c2) / T):
            D, c, a = D2, c2, a2
            if c < best[0]: best = (c, a, D[:])
        if it % 5000 == 0: print('途中', it, '最小', best[0], flush=True)
        T = max(0.05, 3.0 * (1 - it / iters))
    print('TOP', TOP, 'A0', A0, 'seed', seed, '最小の帯の単位', best[0], '面積', best[1], '谷', ''.join(best[2]), flush=True)
