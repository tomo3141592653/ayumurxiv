"""(C) Case A の A2（d < τ < s′ < d′）の形の語を組んで探す。cA_construct.py の (MC) の塊を外し、d の後を
d, x−1, x, x+1 = τ₀, x+2, x+1, x（h₀ の下り）, x−1 = s′, (W′ の谷), x−1, x, x+1 = d′ にする。
前の部分は、登りの途中の深いうろつき（帯の外）・x−2 から潜る谷・d の直前の x−2 からの小さな谷を乱数で混ぜる。
x, x+1, x+2 ∈ T₁、[x−7, x+2] に Type II なし、s₂ > T₁ を満たす語の Σ_{x−5}^{x+1} c と W₂ の払いを出す（cA_construct.value）。
python3 cA_construct_a2.py seed trials
"""
import random, sys
import cA_construct, fast_inspect
cA_construct.analyse = fast_inspect.analyse
from cA_construct import value


def build(rng, X):
    w = []; h = 0
    def go(t):
        nonlocal h
        while h < t: w.append('+'); h += 1
        while h > t: w.append('-'); h -= 1
    def dive(dep, k):
        nonlocal h
        hh = h; go(h - dep)
        for _ in range(k): w.append('-'); w.append('+')
        go(hh)
    top = X - 1
    go(X - rng.randint(6, 12))
    if rng.random() < 0.6:   # 帯の外の深いうろつき
        for _ in range(rng.randint(0, 300)):
            if (rng.random() < 0.5 and h < X - 6) or h <= X - 40: w.append('+'); h += 1
            else: w.append('-'); h -= 1
    go(X - rng.randint(2, 5))
    for _ in range(rng.randint(0, 40)):
        r = rng.random()
        if r < 0.3: dive(rng.randint(2, 16), rng.choice([0, 0, 1, 2, 5, 20, 60]))
        elif h < top and r < 0.65: w.append('+'); h += 1
        elif h > X - 16: w.append('-'); h -= 1
        else: w.append('+'); h += 1
    go(X - 2)
    if rng.random() < 0.8: w += ['-', '-', '+', '+']   # d の A の窓
    else: dive(rng.randint(1, 4), rng.choice([0, 1, 2]))
    go(top)
    w += ['+', '-', '+']                  # x、d（x → x−1）、x
    w += ['+', '+', '-', '-', '-']        # τ₀ = x+1、x+2、x+1、x（h₀）、x−1 = s′
    wv = rng.choice([['-', '-', '+', '+'], ['-', '+', '-', '+', '-', '+', '-', '+'], ['-', '-', '-', '+', '+', '+'], ['-', '+', '-', '-', '+', '+']])
    w += wv                               # W′ の谷（L₁ に戻る）
    w += ['+', '+']                       # x、x+1 = d′
    path = rng.choice([['-', '+', '-'], ['-', '+', '-', '+', '-'], ['-', '+', '+', '+', '-', '-', '-']])
    w += path
    w += ['-', '-', '+', '+', '+', '+'] + ['-', '+'] + ['-', '+'] * rng.randint(0, 16)
    h2 = X + 2
    for _ in range(rng.randint(3, 40)):
        if rng.random() < 0.65: w.append('+'); h2 += 1
        else: w.append('-'); h2 -= 1
    return ''.join(w)


if __name__ == '__main__':
    seed = int(sys.argv[1]); trials = int(sys.argv[2])
    rng = random.Random(seed); ok = 0; mn = {}; ex = {}
    for _ in range(trials):
        wd = build(rng, 40); v = value(wd)
        if v is None: continue
        ok += 1; p = v[2]
        if p not in mn or v[0] < mn[p]: mn[p] = v[0]; ex[p] = wd
    print('seed', seed, '試行', trials, '条件を満たす', ok, '払い→最小', dict(sorted(mn.items())), flush=True)
    for p in sorted(ex): print(p, mn[p], ex[p])
