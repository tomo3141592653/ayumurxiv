"""(C) Case A: 古い深い谷が W₂ の入口の証人をただで与えるか。cA_construct の語の前の部分を
「登り → x−2 → 深さ D の谷で底を k 往復 → x−1」に替え、(MC) の塊・順序 5・最小 W₂ はそのまま。
x, x+1, x+2 ∈ T₁ を満たす語の Σ_{x−5}^{x+1} c と W₂ の払いを出す。
python3 cA_deepold.py
"""
import itertools
import random
from cA_construct import value


def build2(rng, X, D, k):
    w = []
    h = 0
    def go(t):
        nonlocal h
        while h < t: w.append('+'); h += 1
        while h > t: w.append('-'); h -= 1
    top = X - 1
    go(X - 2)
    go(X - 2 - D)
    for _ in range(k): w.append('-'); w.append('+')
    go(top)
    # (MC): s′ = x−1、g = (x−1, x−2, x−1)、V = (x−1, x−2, x−3, x−4, x−3, x−2, x−1)
    g = ['-', '+']; V = ['-', '-', '-', '+', '+', '+']
    w += (g + V) if rng.random() < 0.5 else (V + g)
    # d−1 = x−1 → d = x（初到達）
    w += ['+']                      # 時刻 d で x
    w += ['-', '+', '+', '+', '-']  # d+1 x−1, d+2 x, d+3 x+1(τ₀), d+4 x+2, d+5 x+1 = d′
    o6 = rng.random() < 0.5
    if o6: path = ['-', '+', '+', '+', '-', '-', '-']   # 順序 6: d′, x, x+1, x+2 = τ₁, x+3, x+2, x+1, s₂ = x
    else: path = rng.choice([['-', '+', '-'], ['-', '+', '-', '+', '-']])   # 順序 5
    w += path                       # d′ から s₂（x）へ
    w += ['-', '-', '+', '+', '+', '+']   # W₂: x−1, x−2, x−1, x, x+1, x+2 = d₂
    w += ['-', '+']                 # d₂+1 x+1, d₂+2 x+2
    if not o6: w += ['-', '+'] * rng.randint(0, 16)   # 順序 5: d′ の B 窓のために x+2 ↔ x+1 の往復
    # 後ろ: 登りと寄り道
    h2 = X + 2
    for _ in range(rng.randint(3, 40)):
        if rng.random() < 0.65: w.append('+'); h2 += 1
        else: w.append('-'); h2 -= 1
    return ''.join(w)




def word(X, D, k, mc, path, bounces, pre_osc):
    w = []; h = 0
    def go(t):
        nonlocal h
        while h < t: w.append('+'); h += 1
        while h > t: w.append('-'); h -= 1
    go(X - 2)
    for _ in range(pre_osc): w.append('+'); w.append('-')   # x−2 ↔ x−1
    go(X - 2 - D)
    for _ in range(k): w.append('-'); w.append('+')
    go(X - 1)
    g = ['-', '+']; V = ['-', '-', '-', '+', '+', '+']
    w += (g + V) if mc == 'a' else (V + g)
    w += ['+'] + ['-', '+', '+', '+', '-'] + path
    w += ['-', '-', '+', '+', '+', '+'] + ['-', '+'] + ['-', '+'] * bounces
    w += ['+'] * 6
    return ''.join(w)


if __name__ == '__main__':
    best = {}; ok = 0
    for seed in range(4000):
        rng = random.Random(seed)
        D = rng.randint(2, 24); k = rng.choice([0, 1, 2, 4, 8, 16, 40, 100])
        wd = build2(rng, 30, D, k); v = value(wd)
        if v is None: continue
        ok += 1; p = v[2]
        if p not in best or v[0] < best[p][0]: best[p] = (v[0], D, k, seed)
    print('条件を満たす語', ok)
    for p in sorted(best): print('W₂ の払い', p, '最小', best[p])


def scan(seeds, Ds=range(2, 25), ks=range(0, 151)):
    best = {}
    for seed in seeds:
        for D in Ds:
            for k in ks:
                wd = build2(random.Random(seed), 30, D, k); v = value(wd)
                if v is None: continue
                p = v[2]
                if p not in best or v[0] < best[p][0]: best[p] = (v[0], D, k, seed)
    return best
