"""6本の帰着の弱い形の確かめ（pack.hpp とは別の書き方）。
S(3) は全部の送り手。B1 は x+1 ∈ S, x−1 ∉ S。B2・B3・B4 は x+g ∈ S で、間にも x−1 にも送り手が無いときだけ。C は x+1, x+2 ∈ S。"""
import sys, random
from collections import deque
BASE = dict(s=3, b1=10, b2=8, b3=6, b4=6, c=16)
def instances(S, V):
    out = []
    for x in S:
        out.append((x - 5, x - 1, V["s"]))
        L = x - 1 in S; gap = next((g for g in (1, 2, 3, 4) if x + g in S), None)
        if gap and not L: out.append((x - 5, x + gap - 1, V["b%d" % gap]))
        if x + 1 in S and x + 2 in S: out.append((x - 5, x + 1, V["c"]))
    return out
def M(S, V):
    by = {}
    for lo, hi, v in instances(S, V): by.setdefault(hi, []).append((lo, v))
    q = {}; lo0 = min(S) - 7
    for h in range(lo0, max(S)):
        q[h] = max([q.get(h - 1, 0)] + [q.get(lo - 1, 0) + v for lo, v in by.get(h, [])])
    return q[max(S) - 1]
def closure(V):
    """状態 = (直近5高さの所属の組, 直近9個の Q の差)。組で持つ"""
    s0 = ((0,) * 5, (0,) * 9); best = {s0: 0}; todo = deque([s0])
    while todo:
        k = todo.popleft(); m, d = k                       # m[i] = [p−1−i ∈ S], d[i] = Q(p−2−i) − Q(p−2)
        for a in (0, 1):
            z = 0
            if a:
                z = d[4] + V["s"]
                g = next((i + 1 for i in range(4) if m[i]), None)
                if g and not m[g]: z = max(z, d[4 + g] + V["b%d" % g])
                if m[0] and m[1]: z = max(z, d[6] + V["c"])
                z = max(z, 0)
            v = best[k] + z - 2 * a
            if v < 0: return None, len(best)
            n = ((a,) + m[:4], (0,) + tuple(t - z for t in d[:8]))
            if n not in best or v < best[n]: best[n] = v; todo.append(n)
    return min(best.values()), len(best)
if __name__ == "__main__":
    print("閉包", closure(BASE)); N = 17
    w = min(((M(S, BASE) - 2 * len(S), len(S), sorted(S)) for S in (frozenset(i for i in range(N) if k >> i & 1) for k in range(1, 1 << N, 2))))
    print("S ⊂ {0..%d}, 0 ∈ S の全部: 最小の余り" % (N - 1), w)
    random.seed(3); r = 99
    for _ in range(5000):
        L = random.randint(18, 100); p = random.choice([.3, .5, .7, .85, .95]); S = frozenset([0] + [i for i in range(L) if random.random() < p]); r = min(r, M(S, BASE) - 2 * len(S))
    print("無作為 5000 個の最小の余り", r)
    for k in BASE: V = dict(BASE); V[k] -= 1; print(k, "を1下げる", closure(V))
