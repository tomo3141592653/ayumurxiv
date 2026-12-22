"""ladder_rec_test.py の写しで、ladder_ilp_rec_valley を使う。ladder_ilp_rec（記録折り返しの行と無払いの 3 単位）の健全性の乱択検査。
0 から始まる乱歩で、T を「それまでの最高点に着いた時刻」に取り、L_j = u_T + 1 − j。
実在する証人から要求を 1〜3 個選び、L5 への初到達（R の時刻）から T までの帯 L1..L5 の
実際の単位 4D₀ + D₁（払いは fast_inspect.analyse の語全体での数え）が ILP の最小以上かを見る。
python ladder_rec_test.py 種 回数"""
import random, sys
sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
from fast_inspect import analyse
from ladder_ilp_rec_valley import solve
seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1
N = int(sys.argv[2]) if len(sys.argv) > 2 else 30
random.seed(seed)
bad = done = 0
while done < N:
    n = random.randint(30, 90)
    w = ''.join(random.choice('+-') for _ in range(n)) + '+' * 30
    u, P, cnt, kind, first, T1t, T2 = analyse(w)
    tops = [t for t in range(1, n) if u[t] == max(u[:t + 1]) and u[t] >= int(__import__("os").environ.get("TOPMIN", 6))]
    if not tops: continue
    T = random.choice(tops); top = u[T]
    L = lambda j: top + 1 - j
    F5 = first[L(5)]
    cands = {}
    for wt in range(F5, T):
        for j in (3, 4, 5):
            if u[wt] == L(j):
                S = -sum(u[t] - L(j) for t in range(wt, T))
                cands.setdefault((j, S), wt)
    if not cands: continue
    reqs = random.sample(sorted(cands), min(len(cands), random.randint(int(__import__("os").environ.get("RMIN", 1)), int(__import__("os").environ.get("RMAX", 3)))))
    unit = lambda c: 4 if c == 0 else (1 if c == 1 else 0)
    real = sum(unit(cnt[i]) for i in range(F5, T) if w[i] == '-' and L(5) <= u[i] <= L(1))
    import os as _o; _H = int(_o.environ.get("H", 5)); _R = int(_o.environ.get("REC", 7))
    best, order = solve(reqs, record=_R, H=_H, count=range(1, 6))
    done += 1
    flag = best is None or best > real
    if flag: bad += 1
    print(('不健全? ' if flag else '') + f'reqs {reqs} ILP {best} 実際 {real} T {T} top {top}', flush=True)
print('不一致', bad, '/', done)
