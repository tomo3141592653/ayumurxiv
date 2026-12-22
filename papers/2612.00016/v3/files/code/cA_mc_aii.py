"""(C) Case A (b)、(MC) の形が (a-ii)（d と d′ の間に x の別の下り）で現れる場合。
(MC) の枝（cA_mc.py と同じ: e₀, g, f は A / 無払い、e₁ は A / 無払い / B だけ）× (a-ii) の尾（tails_aii_gen、k = 0、v = 9、尾の x 以下の下り ≤ UMAX）
× 尾の下りの払われ方。W₂ の要求は尾の [d, d′) の和から、(C) の単位は尾の x+1 の下り（d′ 以外）。目標 13（両方）/ 10（片方）。
python3 cA_mc_aii.py UMAX
"""
import sys, itertools
from ladder_ilp import solve
import tails_aii_gen as TG
UMAX = int(sys.argv[1])
WK = {'a': [1, 2, 1, 2, 3, 4, 3, 2, 1], 'b': [1, 2, 3, 4, 3, 2, 1, 2, 1]}   # 順序 (a): g が先、(b): V が先
REQ = {'a': {'g': (3, 3), 'e0': (3, 6), 'e1': (4, 12), 'f': (5, 17)},
       'b': {'e0': (3, 3), 'g': (3, 6), 'e1': (4, 7), 'f': (5, 10)}}
memo = {}
def val(reqs, kw):
    key = (tuple(sorted(reqs)), tuple(sorted((k, str(v)) for k, v in kw.items())))
    if key not in memo:
        v = solve(list(key[0]), H=7, **kw)[0]
        memo[key] = v if v is not None else 10**6
    return memo[key]
def bound(reqs, kw, need):
    best = 0
    for k in range(1, min(4, len(reqs)) + 1):
        for sub in itertools.combinations(reqs, k):
            best = max(best, val(sub, kw))
            if best >= need: return best
    return best
worst = None
for o in 'ab':
    Wk = WK[o]
    for full in TG.tails(0, UMAX, 9):
        Ls = list(Wk[:-1]) + [Wk[-1]] + [-r for r in full]
        T = len(Ls); oo = len(Wk); D = oo
        dpi = len(full) - 3
        t2 = sum(full[i] + 2 for i in range(0, dpi)); t3 = sum(full[i] + 3 for i in range(0, dpi))
        cu = sum(1 for i in range(1, dpi) if full[i] == 1 and full[i + 1] == 0)
        tdowns = [i for i in range(oo, T - 3) if Ls[i + 1] == Ls[i] + 1 and Ls[i] >= 0 and i != D]
        opts = []
        for i in tdowns:
            h = Ls[i]; base = h + 2
            r = next(q for q in range(i + 1, T - 1) if Ls[q] == h + 1 and Ls[q + 1] == h)
            inner = any(Ls[s] == base and sum(base - Ls[q] for q in range(s, r)) == -1 for s in range(0, r))
            S = 1 + sum(base - Ls[q] for q in range(0, r))
            Aopt = [(1, [])] if inner else [(1, [(base, S)] if base <= 7 else [])]
            o2 = Aopt if inner else [(4, [])] + Aopt
            if h == 1: o2 = o2 + [(1, [])]
            opts.append(o2)
        sW2 = sum(2 - k for k in Wk); sW3 = sum(3 - k for k in Wk)
        if __import__('os').environ.get('O5') == '1':   # (C) の順序 5、s₂ = d₁ + 1、N = 4 全部払い: e₀ の要求を 1 下げ、e₁ はそのまま、目標 12
            W2 = {'順序 5': ([(2, sW2 + 4 + t2 + 8 - 1, 'ge'), (3, sW3 + 6 + t3 + 11, 'ge')], 12)}
        elif __import__('os').environ.get('W2OFF') == '1':   # 最小でない W₂: e₀ の要求を 1 下げ、目標 11
            W2 = {'e0（最小でない W₂）': ([(2, sW2 + 4 + t2 + 8 - 1, 'ge')], 11)}
        else: W2 = {'両方': ([(2, sW2 + 4 + t2 + 8, 'ge'), (3, sW3 + 6 + t3 + 11, 'ge')], 13), 'e0': ([(2, sW2 + 4 + t2 + 8, 'ge')], 10), 'e1': ([(3, sW3 + 6 + t3 + 11, 'ge')], 10)}
        for e0, g, f in itertools.product('AU', repeat=3):
            for e1 in 'AUB':
                st = {'e0': e0, 'g': g, 'f': f, 'e1': e1}
                U = sum(4 if v == 'U' else 1 for v in st.values())
                base = [REQ[o][k] for k, v in st.items() if v == 'A']
                kw = dict(zero=(1, 2), fresh=True, lastmin={1: 1}) if e1 == 'B' else dict(zero=(1,), fresh=True, lemB=dict(c2=2, l3=True))
                for combo in itertools.product(*opts):
                    eu = sum(c[0] for c in combo); er = [q for c in combo for q in c[1]]
                    for wn, (ex, need) in W2.items():
                        have = U + eu + cu
                        tot = have + (bound(base + er + ex, kw, need - have) if have < need else 0)
                        if worst is None or tot - need < worst[0]: worst = (tot - need, o, st, wn, tot, full, combo)
                        if tot < need: print('届かない', o, st, wn, tot, need, full, flush=True)
print('最小の余裕', worst)
