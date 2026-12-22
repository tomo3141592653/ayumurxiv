"""§5.3 の帰着の、定義どおりの確かめ（dp_closure.py とは別の書き方）。
送り手の集合 S ⊂ {0..n-1} を全部回し、当てはまる局所不等式を区間 [lo, hi]・値 v の一覧にして、
重ならない区間の値の和の最大 M(S) を求める（区間行列は完全単模なので、これが「f ≥ 0 で全不等式を満たす f の和の最小」に等しい）。
M(S) ≥ 2|S| を確かめ、値を1つ下げたときの最小の反例を出す。
# no-test: 探索用
"""
import sys
from itertools import combinations
BASE = dict(s=3, b1=8, b2=8, b3=6, b4=6, c=14, t013=14, t014=12)
def intervals(S, V):
    out = []
    for x in S:
        out.append((x - 5, x - 1, V["s"]))
        if x + 1 in S and x - 1 not in S: out.append((x - 5, x, V["b1"]))
        if x + 2 in S: out.append((x - 5, x + 1, V["b2"]))
        if x + 3 in S: out.append((x - 5, x + 2, V["b3"]))
        if x + 4 in S: out.append((x - 5, x + 3, V["b4"]))
        if x + 1 in S and x + 2 in S: out.append((x - 5, x + 1, V["c"]))
        if x + 1 in S and x + 3 in S: out.append((x - 5, x + 2, V["t013"]))
        if x + 1 in S and x + 4 in S: out.append((x - 5, x + 3, V["t014"]))
    return out
def packing(S, V):
    iv = intervals(S, V)
    lo0 = min(S) - 6; hi0 = max(S) + 4
    M = {lo0: 0}
    by_hi = {}
    for lo, hi, v in iv: by_hi.setdefault(hi, []).append((lo, v))
    for h in range(lo0 + 1, hi0 + 1):
        M[h] = max([M[h - 1]] + [M[lo - 1] + v for lo, v in by_hi.get(h, [])])
    return M[hi0]
def scan(n, V):
    worst = None
    for mask in range(1, 1 << n, 2):          # 0 ∈ S としてよい（平行移動）
        S = frozenset(i for i in range(n) if mask >> i & 1)
        gap = packing(S, V) - 2 * len(S)
        if worst is None or gap < worst[0] or (gap == worst[0] and len(S) < len(worst[1])): worst = (gap, sorted(S))
        if gap < 0: return worst
    return worst
if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 17
    print("n =", n, "提案の値: 最小の余りと例", scan(n, BASE))
    for k in BASE:
        V = dict(BASE); V[k] -= 1
        print(k, "を1下げる:", scan(n, V))
