import sys, time
from myclosure import *
t=time.time(); what=sys.argv[1]
nar = [t_ for t_ in TABLE if t_[0] not in ("B2", "B3")] + [("B2", (-2,), (-1, -3), 7, 8), ("B2L", (-2, -3), (-1,), 7, 8), ("B3", (-3,), (-1, -2, -4), 8, 6)]
if what=="main": print("表どおり:", closure(TABLE), flush=True); print("closure.cpp の形:", closure(nar), flush=True)
if what=="low":
    for i, t_ in enumerate(TABLE):
        low = TABLE[:i] + [t_[:4] + (t_[4] - 1,)] + TABLE[i + 1:]; print(f"  {t_[0]} を {t_[4]-1} に: {closure(low)}", flush=True)
if what=="brute":
    N=int(sys.argv[2]); worst=(99,None)
    for k in range(1 << N):
        S = [0] + [i + 1 for i in range(N) if k >> i & 1]; d = M(S, TABLE) - 2 * len(S)
        if d < worst[0]: worst = (d, S)
    print(f"総当たり S ⊂ {{0..{N}}} ∋ 0: 最小の M−2|S| =", worst, flush=True)
if what=="rand":
    import random
    rnd = random.Random(5); w2 = 99
    for _ in range(int(sys.argv[2])):
        n = rnd.randint(10, 120); pr = rnd.choice([0.2, 0.35, 0.5, 0.65, 0.8]); S = [i for i in range(n) if rnd.random() < pr] or [0]
        w2 = min(w2, M(S, TABLE) - 2 * len(S))
    print("乱数の S: 最小", w2, flush=True)
print("秒", round(time.time()-t,1))
