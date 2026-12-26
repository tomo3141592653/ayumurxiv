"""(C) Case A (b) の深い W（L₅ より下に潜る W）を有限の場合に落として確かめる。mode b, c、W2 必須。
W の中で L₆ 以下にいる区間（L₅ の時刻で区切られた極大の区間、「塊」）を骨組みでは L₆ の時刻 1 つで表す（K ≤ 6）。
骨組みの下りは全部数える下り（L₁..L₅）。数える下りが 10 本以上なら W₂ の要求だけで閉じる（lemmas.md）ので、骨組みは下り ≤ MAXD ≤ 9。
塊 p の中身は自由: L_b 基準の和（b ≤ 5）は骨組みより x_p(b) = β_p + (ℓ_p − 1)(6 − b) ≥ 0 だけ小さく、L₆ 基準は β_p ≥ 0 だけ小さい。
緩和（どれも起こりうる場合を増やすだけ）:
 - 範囲に塊があれば、等式 "和 = c" は "骨組みの和 ≥ c"（L_b ≤ L₅ の証人、W_x、L₂ の B 窓）、s′ より前への要求 (b, S) は (b, S_骨組み, 'le')。
 - L₄ の下りの証人（L₆）は塊の中に立ちうる: 塊の時刻 p から r までの骨組みの和 ≥ −1 なら内側。
 - L₅ の下り（塊の入口）は A で 1 単位、要求なし。
 - W₂ の要求は (2, n + 15 + 2k, 'ge')、(3, 2n + 26 + 4k, 'ge')（n は骨組みの長さ − 1、実際の n はそれ以上）、(C) の x+1 の単位は k（j_min ≥ 0）。
 - 尾の P は塊でいくらでも大きくできるので k は 0（c）/ 1..K_NEED（b）を全部。
 - C1（L₁ の B）は塊が範囲に入ると面積 ≥ 5 で成り立たないので骨組みのまま。lemB の c2 は骨組みの値（小さい方が弱い）。
python3 bc_deep.py K_NEED MAXD mode
"""
import sys, itertools, functools
from ladder_ilp import solve

K_NEED = int(sys.argv[1]) if len(sys.argv) > 1 else 8
MAXD = int(sys.argv[2]) if len(sys.argv) > 2 else 9
MODE = sys.argv[3] if len(sys.argv) > 3 else 'c'
DPRIME = '--dprime' in sys.argv
import os
PLO = int(os.environ.get('PLO', '9'))   # 順 d<d′<τ では P − 3k ≥ 4
PBASE = {9, 14, 15} if '--gap' in sys.argv else set(range(PLO, 18))
SMAX = 12
BMAX = 4   # 逆順の b の上限（試し）
EXTRA = []   # aii_combo が尾の下りの要求を入れる
LEMB = os.environ.get('LEMB') == '1'
MIND = int(os.environ.get('MIND', '0'))   # 下りがこれより少ない W は飛ばす
HREQ = int(os.environ.get('HREQ', '5'))   # W の下りの証人の要求を L_HREQ まで使う（ILP の H もそこまで、数える高さは L₁..L₅ のまま）
PBMAX = int(os.environ.get('PBMAX', '4'))   # pre_bound で試す要求の組の大きさの上限
C2 = None
JTAIL = 0
W2 = os.environ.get('W2', '')   # (C) Case A (b): W₂ の払われた下りの s′ より前の証人の要求を足す（both / e0 / e1）。mode c のみ
ORDO = __import__('os').environ.get('ORDO') == '1'
W2OFF = int(__import__('os').environ.get('W2OFF', '0'))   # 最小でない W₂: e₀ の要求を 1 下げる（[s₂, r₀) ≥ 3）
ONLY = set(open(os.environ['ONLY']).read().split('\n')) if os.environ.get('ONLY') else None   # この形（空白区切りの K）だけ調べる
FRESH = os.environ.get('FRESH') == '1'   # 梯子 ILP に Lemma F′
T2S = tuple(sorted(int(t) for t in os.environ['T2J'].split(','))) if os.environ.get('T2J') else ()   # Type II の高さ L_j（複数ならカンマ区切り。c′ は L_{j−1} で −2、Lemma TII で窓の外の下りは数える）
T2J = T2S if T2S else None
import os as _os
L1FREE = _os.environ.get('L1FREE') == '1'   # 上の (1 − D₂(L₁)) を足す（Type II が L₂ だけで L₁ ∉ T₁ のとき）
T2X = os.environ.get('T2X') == '1'   # Type II で ladder_ilp の t2x（区切り f_{L_{j−2}}、Eq、Computation 1）と W の中の小さな直し
AII = '--aii' in sys.argv   # (a-ii): (d, d′) に x の別の下り。尾は P − 3k ≥ 9 だけ、mode c では L₁ の B はどの下りでもよい（x+1 への記録の up が d の後の谷で遅れうる）   # 'c': f_x = d、W = [s′, d−1] / 'b': f_x < d、W = [s′, f_x − 1]


@functools.lru_cache(maxsize=None)
def ilp(reqs, zero, lastm1, implied=(), tot1=0, excl=None, c2=None):
    cnt = None if excl is None else [h for h in range(1, 6) if h not in excl]
    if cnt is None and HREQ > 5: cnt = list(range(1, 6))
    lb = dict(c2=c2, l3=True) if (c2 is not None and FRESH) else None
    best, _ = solve(list(reqs), zero, H=max(5, HREQ), lastmin=({1: lastm1} if lastm1 else None), implied=implied, totmin=({1: tot1} if tot1 else None), t2=T2J, count=cnt, outj=excl, fresh=FRESH, t2x=T2X, lemB=lb)
    return best if best is not None else 10**6   # 実行不能 = その払われ方は起きない

def pre_bound(reqs, zero, lastm1, need, implied=(), tot1=0, excl=None, c2=None):
    # lastm1（s′ の直前の ≥ L2 の区間にある L1 の下り）は、高さ L2 の要求（W_x）と同時には使わない
    # （W_x の証人がその区間の中にあると「最後の区間」の前提が崩れるため）
    reqs = sorted(set(reqs))
    if need <= 0: return need
    best = 0 if (excl is not None and 1 in excl) else max(lastm1 or 0, tot1 or 0)
    for use_last in ([True, False] if lastm1 else [False]):
        pool = [q for q in reqs if not (use_last and q[0] == 2)]
        for size in range(1, min(PBMAX, len(pool)) + 1):
            for sub in itertools.combinations(pool, size):
                v = ilp(tuple(sub), zero, lastm1 if use_last else 0, implied, tot1, excl, c2)
                best = max(best, v)
                if best >= need: return best
    return best


def walks(maxd):
    out = []
    def rec(path, downs):
        if len(path) > 1 and path[-1] == 1:
            if 6 in path: out.append(tuple(path))
        if downs == maxd and path[-1] == 1: return
        k = path[-1]
        if downs < maxd and k < 6: rec(path + [k+1], downs+1)
        if k > 1: rec(path + [k-1], downs)
    rec([1], 0)
    return out

def analyse2(K, par):
    """塊が 1 つの骨組みで、塊の (λ, β)（λ = ℓ − 1、β = L₆ より下の面積）を与えて調べる。par = (λ, β) か 'big'（β ≥ TBIG）。
    小さいとき: 和は全部ちょうど（L₆ の証人だけ、塊の中の時刻からの残り v ∈ [0, β] を自由に）。big: 塊を含む等式は成り立たない（L₆ の塊の中の証人を除く）、要求は 'le'。"""
    n = len(K) - 1
    ps = [q for q in range(n + 1) if K[q] == 6]
    pars = dict(zip(ps, par))
    isbig = {q: pars[q] == 'big' for q in ps}
    lb = {q: ((0, TBIG) if isbig[q] else pars[q]) for q in ps}
    big = any(isbig.values())
    def X(q, b): return lb[q][1] + lb[q][0] * (6 - b)
    def ssum(s, r, b):   # (真の和（big は β = TBIG、λ = 0 で）, 範囲に big の塊があるか)
        sm = sum(b - K[q] for q in range(s, r))
        inb = [q for q in ps if s <= q < r]
        return sm - sum(X(q, b) for q in inb), any(isbig[q] for q in inb)
    def eq(s, r, b, c):
        v, hb = ssum(s, r, b)
        if hb: return False
        return v == c
    area = sum(k - 1 for k in K) + sum(lb[q][1] + 5 * lb[q][0] for q in ps)
    nn = n + sum(lb[q][0] for q in ps)
    downs = [t for t in range(n) if K[t+1] == K[t] + 1]
    info = []
    for t in downs:
        h = K[t]
        r = next(q for q in range(t+1, n) if K[q] == h+1 and K[q+1] == h)
        base = h + 2
        if h == 5:
            info.append(dict(t=t, h=h, r=r, inner=True, S=None, dip=False)); continue
        if base <= 5:
            inner = any(K[s] == base and eq(s, r, base, -1) for s in range(0, r))
        else:   # base 6: 証人は塊の中の L₆ の時刻、和 = −v + [p+1, r) の和、v ∈ [0, β]
            inner = False
            for p in ps:
                if p >= r: continue
                rest, hb = ssum(p + 1, r, 6)
                if hb: continue
                if rest + 1 >= 0 and (isbig[p] or rest + 1 <= lb[p][1]): inner = True
        v, hb = ssum(0, r, base)
        Sreq = (base, 1 + v, 'le') if hb else (base, 1 + v)
        dip = (t + 2 <= n and K[t+2] == h)
        info.append(dict(t=t, h=h, r=r, inner=inner, S=Sreq, dip=dip))
    sig1 = [s for s in range(n+1) if K[s] == 1 and sum(K[q]-1 for q in range(s, n+1)) == (2 if MODE == 'c' else 1)]
    b1 = None
    if sig1:
        s0 = min(sig1)
        b1 = next((d['t'] for d in info if d['h'] == 1 and d['t'] >= s0), None)
    sig2in = [s for s in range(n) if K[s] == 2 and eq(s, n, 2, -1)]
    Qv, inb = ssum(0, n, 2); Qs = -1 - Qv
    b2opts = []
    first2 = next((d['t'] for d in info if d['h'] == 2), None)
    if True:   # big でも同じ（Q は X = TBIG での値が下限、sig2in は塊を含む窓を除く）
        if Qs >= 0 and first2 is not None: b2opts.append((first2, Qs, 0, False))
        if sig2in:
            s0 = min(sig2in)
            g = next((d['t'] for d in info if d['h'] == 2 and d['t'] >= s0), None)
            if g is not None: b2opts.append((g, 0, 0, False))
        b2opts.append((None, 0, max(Qs, 0), True))
        if not sig2in and Qs != 0: b2opts.append((None, 0, 0, False))
    if MODE == 'c': ks = [0]
    else: ks = list(range(1, K_NEED + 1)) if big else list(range(1, (area - PLO - 1)//3 + 1))
    opts = []
    for kk in ks:
        tgt = -3 if MODE == 'c' else -(5*kk + 3)
        sx_in = any(K[s2] == 2 and eq(s2, n+1, 2, tgt) for s2 in range(n+1))
        v, hb = ssum(0, n+1, 2)
        S = -tgt + v
        wx = [] if sx_in else [((2, S, 'le') if hb else (2, S))]
        if big:
            w2r = []
            if W2 in ('both', 'e0'): w2r.append((2, -W2OFF + nn + (14 if AII else 15) + 2*kk, 'ge'))
            if W2 in ('both', 'e1'): w2r.append((3, 2*nn + (24 if AII else 26) + 4*kk, 'ge'))
            opts.append((wx, w2r, kk)); continue
        P = area - 1
        if AII:
            Pc = P - 3 * kk
            if ORDO:   # 順序 O: [d, d′] ≤ x+1、[d′, τ) ≥ 5 / 7
                if Pc < 4: continue
                lmin = max(1, -(-(Pc - 1) // 2))
                tl2 = Pc - 2 + lmin + 5; tl3 = Pc - 2 + 2 * lmin + 7
            else:
                if Pc < 9: continue
                lmin = max(4, -(-Pc // 3) - 1)
                tl2 = Pc - 2 + lmin; tl3 = Pc - 2 + 2 * lmin
            sW2 = (nn + 1) - area; sW3 = 2 * (nn + 1) - area
            w2r = []
            if W2 in ('both', 'e0'): w2r.append((2, -W2OFF + sW2 + 4 + 5 * kk + tl2 + 8, 'ge'))
            if W2 in ('both', 'e1'): w2r.append((3, sW3 + 6 + 7 * kk + tl3 + 11, 'ge'))
            opts.append((wx, w2r, kk)); continue
        if not ((P - 3*kk) in PBASE or (P - 3*kk) >= 18): continue
        Pc = P - 3 * kk
        pr = [((Pc - 4 - 3 * j) // 5, j) for j in range(0, max(Pc, 0)) if Pc - 4 - 3 * j >= 5 and (Pc - 4 - 3 * j) % 5 == 0]
        if not pr: continue
        jmin = min(j for a, j in pr); lmin = min(3 + 2 * a + 2 * j for a, j in pr)
        tl2 = max(12, Pc - 2 + lmin); tl3 = max(17, Pc - 2 + 2 * lmin)
        sW2 = (nn + 1) - area; sW3 = 2 * (nn + 1) - area
        w2r = []
        if W2 in ('both', 'e0'): w2r.append((2, -W2OFF + sW2 + 4 + 5 * kk + tl2 + 8, 'ge'))
        if W2 in ('both', 'e1'): w2r.append((3, sW3 + 6 + 7 * kk + tl3 + 11, 'ge'))
        opts.append((wx, w2r, kk + jmin))
    if not opts: return None
    global C2
    c2s = sum(max(0, K[q] - 2) for q in range(0, n)) - sum(1 for q in range(0, n) if K[q] == 1)
    C2 = (c2s + sum(lb[q][1] + 3 * lb[q][0] for q in ps)) if LEMB else None   # 塊は L₂ より下の面積に β + 3λ を足す（骨組みの L₆ の時刻の 4 は c2s に入っている）
    wlev = set(K[t] for t in range(n) if K[t+1] == K[t] + 1)
    implied = tuple(h for h in (1, 2, 3) if (h + 2) not in wlev)
    worst = None
    b1list = ([b1] if b1 is not None else [None])
    if AII and MODE == 'c': b1list = [None] + [d['t'] for d in info if d['h'] == 1]
    for b1use in b1list:
        for (b2use, q, t1, d2pre) in b2opts:
            free = [d for d in info if not d['inner']]
            for choice in itertools.product([0, 1], repeat=len(free)):
                chosen = {d['t']: c for d, c in zip(free, choice)}
                units = 0; reqs = []; ok = True
                for d in info:
                    A = d['inner'] or chosen.get(d['t'], 0) == 1
                    B = (d['t'] == b1use) or (d['t'] == b2use)
                    if A and B:
                        if not d['dip']: ok = False; break
                        u = 0
                    elif A or B: u = 1
                    else: u = 4
                    units += u
                    if A and not d['inner'] and d['h'] + 2 <= HREQ: reqs.append(d['S'])
                if not ok: continue
                zero = (1,) + (() if d2pre else (2,))
                tot = min(units + e + pre_bound(reqs + wx + w2r, zero, q, K_NEED - units - e, implied, t1, None, C2) for wx, w2r, e in opts)
                if worst is None or tot < worst[0]:
                    worst = (tot, units, reqs, b1use, b2use, q, t1, d2pre)
                if tot < K_NEED: return worst
    return worst

TBIG = int(os.environ.get('TBIG', '40'))

if __name__ == '__main__':
    for line in open(sys.argv[4]):
        K = tuple(int(v) for v in line.split())
        if not K: continue
        one = [(0, 0)] + [(lam, beta) for lam in range(2, 2 * TBIG + 1, 2) for beta in range(lam // 2, min(TBIG, (lam // 2) ** 2 + 1))] + ['big']
        pars = list(itertools.product(one, repeat=K.count(6)))
        lo = None; bad = []
        for par in pars:
            res = analyse2(K, par)
            if res is None: continue
            if lo is None or res[0] < lo[0]: lo = (res[0], par, res)
            if res[0] < K_NEED: bad.append((par, res[0]))
        print(' '.join(map(str, K)), '最小', lo[0] if lo else None, lo[1] if lo else None, '届かない (λ,β)', bad[:12], len(bad), flush=True)
