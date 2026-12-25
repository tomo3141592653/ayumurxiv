"""独立な照合: ランダムな S について、局所条件のもとで Σf の最小を LP（双対＝区間の分数詰め込みも含む）で出し、2|S| 以上かを見る。
LP の最小が 2|S| 以上なら、整数の詰め込みより強い意味で成り立つ。  # no-test: 探索用
"""
import random, sys
import numpy as np
from scipy.optimize import linprog
def cons(S, c3=14):
    S = set(S); out = []
    for x in S:
        out.append((x - 5, x - 1, 3))
        if x + 1 in S and x - 1 not in S: out.append((x - 5, x, 8))
        if x + 2 in S: out.append((x - 5, x + 1, 8))
        if x + 3 in S: out.append((x - 5, x + 2, 6))
        if x + 4 in S: out.append((x - 5, x + 3, 6))
        if x + 1 in S and x + 2 in S: out.append((x - 5, x + 1, c3))
        if x + 1 in S and x + 3 in S: out.append((x - 5, x + 2, 14))
        if x + 1 in S and x + 4 in S: out.append((x - 5, x + 3, 12))
    return out
def lpmin(S, c3=14):
    lo = min(S) - 5; n = max(S) + 4 - lo + 1
    cs = cons(S, c3); A = np.zeros((len(cs), n)); b = np.zeros(len(cs))
    for i, (l, h, v) in enumerate(cs): A[i, l - lo:h - lo + 1] = -1; b[i] = -v
    r = linprog(np.ones(n), A_ub=A, b_ub=b, bounds=(0, None), method="highs")
    return r.fun
random.seed(1); worst = 9
for trial in range(int(sys.argv[1])):
    L = random.randint(1, 60); p = random.choice([0.2, 0.4, 0.6, 0.8, 0.95, 1.0])
    S = [i for i in range(L) if random.random() < p] or [0]
    v = lpmin(S) - 2 * len(S); worst = min(worst, v)
    assert v > -1e-7, (S, v)
print("LP 最小 − 2|S| の最小:", worst)
# 13 の反例
S = list(range(70)); f = {h: (1 if (h + 5) % 7 == 0 else 2) for h in range(-5, 69)}
ok = all(sum(f.get(h, 0) for h in range(l, hh + 1)) >= v for l, hh, v in cons(S, 13))
print("c3=13 の反例: 条件を全部満たす =", ok, " Σf =", sum(f.values()), " 2|S| =", 2 * len(S), " LP最小(c3=13) =", lpmin(S, 13), " LP最小(c3=14) =", lpmin(S, 14))
