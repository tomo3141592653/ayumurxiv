"""最小の語（F=44、合計17）の時刻330以後に、高さ16を割らない長い閉じた歩みを乱択で挿入して、
合計と T1(15,16,17) が変わらないかを見る（12/16、圧縮版の前提の点検）。
使い方: uv run long_tail_insert.py [本数]"""
import sys, random, collections as C
import block_swap_test as T
import direct_cpsat_17 as D
from fast_inspect import analyse
free = open('direct_cpsat_17_F44_UB17.txt').read().split('\t')[1].split()[0]
v = free if free.startswith(T.HEAD) else T.HEAD + free
def info(w):
    r = analyse(w + '+' * max(20, len(w) - 294 + 10))
    info.c = r[2][329] if len(w) > 329 else None
    return r[0], tuple(r[5].get(h) for h in (15, 16, 17))
u, t0 = info(v)
h = [u[0]]
for c in v: h.append(h[-1] + (1 if c == '+' else -1))
spots = [i for i in range(330, len(v) + 1) if h[i] >= 16]
print('len', len(v), 'score', D.score(v, 15), 'T1', t0, 'spots', len(spots))
rng = random.Random(16)
out, t1 = C.Counter(), C.Counter()
for _ in range(int(sys.argv[1])):
    i = rng.choice(spots); m = rng.randint(8, 30); room = h[i] - 16
    while True:
        s = ['+'] * m + ['-'] * m; rng.shuffle(s)
        k = low = 0
        for c in s:
            k += 1 if c == '+' else -1; low = min(low, k)
        if low >= -room: break
    x = v[:i] + ''.join(s) + v[i:]
    out[D.score(x, 15)] += 1; t = info(x)[1]; t1[(D.score(x, 15), t, 'cnt329', info.c, '挿入位置<=329' if i <= 329 else '>329')] += 1
print('score', out.most_common(8)); print('T1', t1.most_common(8))
