"""(C) Case A (b)、(MC) の形が f_x < s′（(a-iii-2)）で現れる場合。s′ より前は x+1 まで上がりうるので ladder_ilp を Hmin = −1、
数える高さ x+1..L₅（(C) の範囲。D₂(x+1) = d′ は s′ より後）、x の下り h₀ が s′ より前に 1 本以上（totmin {0: 1}）、D₂(x) = D₂(x+1) = 0 で解く。
(MC) の枝は cA_mc.py と同じ（e₁ が B だけの枝は g′ の議論を使わず、要求なしの 1 単位として緩める）。要求の部分集合の最大を下界にする。
"""
import itertools
from ladder_ilp import solve
REQ = {'a': {'g': (3, 3), 'e0': (3, 6), 'e1': (4, 12), 'f': (5, 17)},
       'b': {'e0': (3, 3), 'g': (3, 6), 'e1': (4, 7), 'f': (5, 10)}}
W2 = {'両方': ([(2, 23, 'ge'), (3, 42, 'ge')], 13), 'e0': ([(2, 23, 'ge')], 10), 'e1': ([(3, 42, 'ge')], 10)}
memo = {}
def val(reqs):
    key = tuple(sorted(reqs))
    if key not in memo:
        v = solve(list(key), zero=(-1, 0), H=7, Hmin=-1, count=list(range(-1, 6)), totmin={0: 1}, fresh=True)[0]
        memo[key] = v if v is not None else 10**6
    return memo[key]
def bound(reqs, need):
    best = 1
    for k in range(1, min(4, len(reqs)) + 1):
        for sub in itertools.combinations(reqs, k):
            best = max(best, val(sub))
            if best >= need: return best
    return best
worst = None
for o in 'ab':
    for e0, g, f in itertools.product('AU', repeat=3):
        for e1 in 'AUB':
            st = {'e0': e0, 'g': g, 'f': f, 'e1': e1}
            U = sum(4 if v == 'U' else 1 for v in st.values())
            base = [REQ[o][k] for k, v in st.items() if v == 'A']
            for wn, (ex, need) in W2.items():
                if U >= need: continue
                tot = U + bound(base + ex, need - U)
                if worst is None or tot - need < worst[0]: worst = (tot - need, o, st, wn, tot)
                if tot < need: print('届かない', o, st, wn, tot, need, flush=True)
print('最小の余裕', worst)
