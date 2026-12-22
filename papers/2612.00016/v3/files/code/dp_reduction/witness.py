"""値を1つ下げたときに帰着が破れる送り手の集合を、状態の探索から取り出し、brute_sets.packing で確かめる。  # no-test: 探索用"""
import sys, os
from collections import deque
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from brute_sets import packing, BASE
def witness(V):
    b = (V["b1"], V["b2"], V["b3"], V["b4"])
    start = (0, (0,) * 9); best = {start: 0}; par = {start: None}; q = deque([start])
    while q:
        key0 = q.popleft(); m, d = key0
        for a in (0, 1):
            z = 0
            if a:
                z = max(z, d[4] + V["s"])
                if m & 3 == 1: z = max(z, d[5] + b[0])
                if m & 2: z = max(z, d[6] + b[1])
                if m & 4: z = max(z, d[7] + b[2])
                if m & 8: z = max(z, d[8] + b[3])
                if m & 3 == 3: z = max(z, d[6] + V["c"])
                if m & 6 == 6: z = max(z, d[7] + V["t013"])
                if m & 12 == 12: z = max(z, d[8] + V["t014"])
            v = best[key0] + z - 2 * a
            key = ((2 * m + a) % 16, (0,) + tuple(x - z for x in d[:8]))
            if v < 0 or key not in best or v < best[key]:
                if v < 0:
                    bits = [a]; k = key0
                    while par[k] is not None: k, aa = par[k]; bits.append(aa)
                    bits.reverse(); return [i for i, t in enumerate(bits) if t]
                best[key] = v; par[key] = (key0, a); q.append(key)
    return None
for k in BASE:
    V = dict(BASE); V[k] -= 1
    S = witness(V)
    if S is None: print(k, "を1下げても破れない"); continue
    S = [x - S[0] for x in S]
    print(k, "を1下げる: |S| =", len(S), " 詰め込みの最大 =", packing(frozenset(S), V), " 2|S| =", 2 * len(S), " S =", S)
