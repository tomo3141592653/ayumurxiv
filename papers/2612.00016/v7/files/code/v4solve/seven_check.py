"""7本の帰着（(T_014) 無し、弱い形: (B_4) も x−1 ∉ S）の確かめ。six_weak_check.py に (T_013) を足した。"""
from collections import deque
import six_weak_check as X
V7 = dict(s=3, b1=9, b2=8, b3=6, b4=6, c=15, t=12)
base = X.instances
def inst(S, V): return base(S, V) + [(x - 5, x + 2, V["t"]) for x in S if x + 1 in S and x + 2 not in S and x + 3 in S]
X.instances = inst
def closure(V):
    s0 = ((0,) * 5, (0,) * 9); best = {s0: 0}; todo = deque([s0])
    while todo:
        k = todo.popleft(); m, d = k
        for a in (0, 1):
            z = 0
            if a:
                z = d[4] + V["s"]; g = next((i + 1 for i in range(4) if m[i]), None)
                if g and not m[g]: z = max(z, d[4 + g] + V["b%d" % g])
                if m[0] and m[1]: z = max(z, d[6] + V["c"])
                if not m[0] and m[1] and m[2]: z = max(z, d[7] + V["t"])
                z = max(z, 0)
            v = best[k] + z - 2 * a
            if v < 0: return None, len(best)
            n = ((a,) + m[:4], (0,) + tuple(t - z for t in d[:8]))
            if n not in best or v < best[n]: best[n] = v; todo.append(n)
    return min(best.values()), len(best)
print("閉包", closure(V7)); N = 16
print("S ⊂ {0..%d}, 0 ∈ S の全部: 最小の余り" % (N - 1), min((X.M(S, V7) - 2 * len(S), len(S), sorted(S)) for S in (frozenset(i for i in range(N) if k >> i & 1) for k in range(1, 1 << N, 2))))
for k in V7: V = dict(V7); V[k] -= 1; print(k, "を1下げる", closure(V))
