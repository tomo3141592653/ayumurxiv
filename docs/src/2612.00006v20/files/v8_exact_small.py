"""小さい n で R_*(n) = max Σ_{a∈A} 1/a（A ⊆ {2..n}、どの2つも lcm > n）を有理数で厳密に求める。
グラフ: 頂点 2..n、lcm(a,b) ≤ n の対に辺。重み 1/a の最大独立集合。
再帰: 連結成分に分けて足す。成分では次数最大の頂点 v で「v を除く」「v を採り閉近傍を除く」の大きい方。メモ化。
和が 1 以上になる集合も数え上げる（n ≤ 11 のときだけ、全部分集合で）。
使い方: python v8_exact_small.py n1 n2 ...
# no-test: 探索用
"""
import sys
from fractions import Fraction
from math import lcm
from functools import lru_cache
from itertools import combinations


def solve(n):
    V = list(range(2, n + 1))
    idx = {v: i for i, v in enumerate(V)}
    nb = [0] * len(V)
    for a, b in combinations(V, 2):
        if lcm(a, b) <= n:
            nb[idx[a]] |= 1 << idx[b]
            nb[idx[b]] |= 1 << idx[a]
    w = [Fraction(1, v) for v in V]
    calls = [0]

    def components(S):
        out = []
        while S:
            low = S & -S
            comp, front = low, low
            while front:
                f = front & -front
                front ^= f
                new = nb[f.bit_length() - 1] & S & ~comp
                comp |= new
                front |= new
            out.append(comp)
            S &= ~comp
        return out

    @lru_cache(maxsize=None)
    def best(S):
        calls[0] += 1
        if S == 0:
            return Fraction(0)
        comps = components(S)
        if len(comps) > 1:
            return sum((best(c) for c in comps), Fraction(0))
        bits = [i for i in range(len(V)) if S >> i & 1]
        if len(bits) == 1:
            return w[bits[0]]
        v = max(bits, key=lambda i: bin(nb[i] & S).count("1"))
        if nb[v] & S == 0:
            return sum((w[i] for i in bits), Fraction(0))
        return max(best(S & ~(1 << v)), w[v] + best(S & ~(1 << v) & ~nb[v]))

    full = (1 << len(V)) - 1
    r = best(full)
    return r, calls[0]


for n in map(int, sys.argv[1:]):
    r, c = solve(n)
    print(f"n = {n}: R_* = {r} ≈ {float(r):.12f}  {'≥ 1' if r >= 1 else '< 1'}  （部分問題 {c} 個）")
    if n <= 11:
        V = list(range(2, n + 1))
        hits = []
        for k in range(1, len(V) + 1):
            for A in combinations(V, k):
                if all(lcm(a, b) > n for a, b in combinations(A, 2)) and sum(Fraction(1, a) for a in A) >= 1:
                    hits.append((A, sum(Fraction(1, a) for a in A)))
        print("   和 ≥ 1 の集合:", hits)
