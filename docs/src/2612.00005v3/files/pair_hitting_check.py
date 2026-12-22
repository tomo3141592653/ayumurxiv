"""Gadagkar (aiXiv:2612.03516) の一般化の総当たり: 2連結 B（位数 k）、S（ℓ個）、頂点対の多重集合 P（q個）について
S を含み各対と交わる連結頂点集合の数 ≥ 1 + μ_{ℓ+q}(k−ℓ) を、ラベル付き全グラフで確かめる。  # no-test: 探索用
"""
import sys
from itertools import combinations, combinations_with_replacement
def mu(k, m):
    q, r = divmod(m, k); return (k - r) * q * (q + 1) // 2 + r * (q + 1) * (q + 2) // 2
def run(k, qmax):
    E = list(combinations(range(k), 2)); pairs = [(1 << a) | (1 << b) for a, b in E]; full = (1 << k) - 1
    ngraph = tight = 0
    for gm in range(1 << len(E)):
        adj = [0] * k
        for i, (a, b) in enumerate(E):
            if gm >> i & 1: adj[a] |= 1 << b; adj[b] |= 1 << a
        if min(bin(x).count("1") for x in adj) < 2: continue
        def conn(X):
            if not X: return False
            seen = X & -X; fr = seen
            while fr:
                v = fr.bit_length() - 1; fr &= ~(1 << v); new = adj[v] & X & ~seen; seen |= new; fr |= new
            return seen == X
        if not conn(full) or any(not conn(full & ~(1 << v)) for v in range(k)): continue
        ngraph += 1
        C = [X for X in range(1, full + 1) if conn(X)]
        for S in range(1, full + 1):
            l = bin(S).count("1"); CS = [X for X in C if X & S == S]
            for q in range(qmax + 1):
                for P in combinations_with_replacement(pairs, q):
                    n = sum(1 for X in CS if all(X & p for p in P)); b = 1 + mu(l + q, k - l)
                    assert n >= b, (k, gm, S, P, n, b)
                    tight += n == b
    print(f"k={k} q≤{qmax}: 2連結 {ngraph} 個、破れなし、等号 {tight} 件", flush=True)
for k, q in [(3, 3), (4, 3), (5, 3), (6, 2)]: run(k, q)
