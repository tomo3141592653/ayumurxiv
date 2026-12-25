"""(C) Case A の A1 の並び（d < s′ < τ）の語を組んで探す。cA_construct.py の (MC) の塊を外し、
d の後（d+1 = x−1）に x−1 以下の乱数の部分 V（深く潜る谷を混ぜる）を入れてから x, x+1 = τ₀, x+2, x+1 = d′ へ上がる。
前の部分には、登りの途中の深いうろつき（帯の外、x−6 以下）も混ぜる。条件と値は cA_construct.value と同じ。
python3 cA_construct_a1.py seed trials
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
    def wander(lo, hi, n):
        nonlocal h
        for _ in range(n):
            if (rng.random() < 0.5 and h < hi) or h <= lo: w.append('+'); h += 1
            else: w.append('-'); h -= 1
    top = X - 1
    go(X - rng.randint(7, 12))
    if rng.random() < 0.7: wander(X - 30, X - 7, rng.randint(0, 300))   # 帯の外の深いうろつき
    go(X - rng.randint(2, 6))
    for _ in range(rng.randint(0, 60)):
        r = rng.random()
        if r < 0.25:
            dep = rng.randint(2, 12); hh = h; go(max(X - 20, h - dep))
            for _ in range(rng.choice([0, 0, 1, 3, 10, 40])): w.append('-'); w.append('+')
            go(hh)
        elif h < top and r < 0.6: w.append('+'); h += 1
        elif h > X - 16: w.append('-'); h -= 1
        else: w.append('+'); h += 1
    go(X - 2)
    w += ['-', '-', '+', '+']   # x−2 から面積 4 の谷: d+1 の up（x−1 → x）が d を A で払う窓
    h = X - 2
    go(top)
    w += ['+', '-', '+']   # x、d（x → x−1）、すぐ x に戻る（d は T₁ 型）
    h = X
    w.append('-'); h = X - 1
    vstart = len(w)
    # V: x−1 以下（深い谷を混ぜる）、最後に x−1。短い V が多い
    for _ in range(rng.choice([0, 0, 1, 2, 3, 5, 10, 40])):
        r = rng.random()
        if r < 0.3:
            dep = rng.randint(2, 14); hh = h; go(max(X - 22, h - dep))
            for _ in range(rng.choice([0, 0, 1, 3, 10, 40])): w.append('-'); w.append('+')
            go(hh)
        elif h < top and r < 0.6: w.append('+'); h += 1
        elif h > X - 16: w.append('-'); h -= 1
        else: w.append('+'); h += 1
    go(top)
    w += ['+']                                   # x
    # (x+1, x)^m: d の B 窓 [d, τ₀) の和（x 基準）が −1 になる m（d, d+1, d+2 で −1、V の和を打ち消す）
    hh = X; vs = 0
    for ch in reversed(w[vstart - 1:]):   # 末尾（x）から V の始まり（d+2 の x）へ戻りながら高さを復元
        pass
    hts = []; cur = X
    for ch in w[vstart - 1:]:
        hts.append(cur); cur += 1 if ch == '+' else -1
    vs = sum(t - X for t in hts)          # d+2 から x に戻る直前まで
    m = -vs
    if m < 0: m = 0
    w += ['+', '-'] * m
    w += ['+', '+', '-']                         # τ₀ = x+1、x+2、d′ = x+1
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
        wd = build(rng, 30); v = value(wd)
        if v is None: continue
        ok += 1; p = v[2]
        if p not in mn or v[0] < mn[p]: mn[p] = v[0]; ex[p] = wd
    print('seed', seed, '試行', trials, '条件を満たす', ok, '払い→最小', dict(sorted(mn.items())), flush=True)
    for p in sorted(ex): print(p, mn[p], ex[p])
