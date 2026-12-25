"""(B₁) Case B(c)（m(x) = 1, f_x = d, s′ < d）を機械的に確かめる。

W = [s′, d−1] の高さ列 K（L 番号、K ≥ 1、両端 1、面積 Σ(K−1) ≥ 10）を全部並べ、下りごとの払われ方を全部試す。
 - A: 戻りの上り r の証人（高さ L_{h+2}）が W の中にあれば必ず A。無ければ s′ より前の要求 (h+2, S) を出す（h+2 ≤ 5 のときだけ使う）。
 - B: L1 は C1（[σ, d) の面積ちょうど 2）、L2 は x への記録の up（時刻 d−1、窓 [σ, d−1) の和 −1）。L3 以下は Lemma F で無し。
       L2 の窓が s′ より前から始まるときは [σ, s′) は ≥ L2 で、そこの L1 の時刻の数 Q だけ s′ より前に L1 の下りがある。
 - 無払い: 証人がどこにも無いとき。
 - D2 = A かつ B（Type I なので一歩の谷だけ）。
単位: 無払い 4、一回 1、D2 0（高さ 1..5 だけ数える）。s′ より前は ladder_ilp の最小（要求の部分集合で下界）。
合計が K 未満になりうる形と払われ方を出す。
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
TAILW2 = None
ORDO = __import__('os').environ.get('ORDO') == '1'   # 順序 O の W₂ の尾
ORDDEC3 = int(__import__('os').environ.get('ORDDEC3', '0'))   # 深さ D の谷の L₃ 基準の寄与は −D² + 6D − 3（D ≤ 5 で ≥ 0）: U = 5 は 0、U = 6 は 3
ORDDEC = int(__import__('os').environ.get('ORDDEC', '0'))
W2OFF = int(__import__('os').environ.get('W2OFF', '0'))   # 最小でない W₂: e₀ の要求を 1 下げる（[s₂, r₀) ≥ 3）
ONLY = set(open(os.environ['ONLY']).read().split('\n')) if os.environ.get('ONLY') else None   # この形（空白区切りの K）だけ調べる
FRESH = os.environ.get('FRESH') == '1'   # 梯子 ILP に Lemma F′
T2S = tuple(sorted(int(t) for t in os.environ['T2J'].split(','))) if os.environ.get('T2J') else ()   # Type II の高さ L_j（複数ならカンマ区切り。c′ は L_{j−1} で −2、Lemma TII で窓の外の下りは数える）
T2J = T2S if T2S else None
import os as _os
L1FREE = _os.environ.get('L1FREE') == '1'   # 上の (1 − D₂(L₁)) を足す（Type II が L₂ だけで L₁ ∉ T₁ のとき）
T2X = os.environ.get('T2X') == '1'   # Type II で ladder_ilp の t2x（区切り f_{L_{j−2}}、Eq、Computation 1）と W の中の小さな直し
AII = '--aii' in sys.argv   # (a-ii): (d, d′) に x の別の下り。尾は P − 3k ≥ 9 だけ、mode c では L₁ の B はどの下りでもよい（x+1 への記録の up が d の後の谷で遅れうる）   # 'c': f_x = d、W = [s′, d−1] / 'b': f_x < d、W = [s′, f_x − 1]

def walks(maxd):
    # L1 から L1 へ、K ≥ 1、下りの数 ≤ maxd
    out = []
    def rec(path, downs):
        if len(path) > 1 and path[-1] == 1:
            out.append(tuple(path))
        if downs == maxd and path[-1] == 1: return
        k = path[-1]
        # 下り
        if downs < maxd: rec(path + [k+1], downs+1)
        if k > 1: rec(path + [k-1], downs)
    rec([1], 0)
    return out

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

def w2_option(K, n, area, kk):
    """(C) Case A (b): W₂ の払われた下りの s′ より前の証人の要求と、(C) が数える x+1 の下りの数（往復 kk 本 + 尾の j_min）。
    [f_x, d) は x, x+1 の往復 kk 回（L₂ 基準 5kk、L₃ 基準 7kk）、[d, d′] は P_c = P − 3kk = 5a + 3j + 4（a ≥ 1）、len = 3 + 2a + 2j、
    [d, d′) の和は L₂ 基準 P_c − 2 + len、L₃ 基準 + len。[d′, s₂) ≥ 8 / 11。W の中に証人が立ちうるなら要求は入れない。
    尾の形が無ければ None。"""
    Pc = area - 1 - 3 * kk
    if ORDO:   # 順序 O（d < d′ < τ、T₁ = τ）: [d, d′] は ≤ x+1 なので len ≥ ⌈(P_c − 1)/2⌉。[d′, τ) ≥ 5 / 7（x より 3 段以上の谷が無い場合）
        if Pc < 4: return None
        lmin = max(1, -(-(Pc - 1) // 2))
        tl2 = Pc - 2 + lmin + 5 - ORDDEC; tl3 = Pc - 2 + 2 * lmin + 7 - ORDDEC3   # ORDDEC: (d′, τ) の谷の下りが U = 5, 6 本なら L₂ の和が 5, 12 まで下がりうる（L₃ は使わない）
        sW2 = sum(2 - K[q] for q in range(0, n + 1)); sW3 = sum(3 - K[q] for q in range(0, n + 1))
        w2r = []
        if W2 in ('both', 'e0'): w2r.append((2, -W2OFF + sW2 + 4 + 5 * kk + tl2 + 8, 'ge'))
        if W2 in ('both', 'e1'): w2r.append((3, sW3 + 6 + 7 * kk + tl3 + 11, 'ge'))
        return (w2r, kk)
    if AII and TAILW2 is not None:   # aii_w2.py が尾を並べて渡す: [d, d′) の L₂・L₃ 基準の和、尾の中の x+1 の下りの数
        t2, t3, cu = TAILW2
        sW2 = sum(2 - K[q] for q in range(0, n + 1)); sW3 = sum(3 - K[q] for q in range(0, n + 1))
        w2r = []
        if W2 in ('both', 'e0'): w2r.append((2, -W2OFF + sW2 + 4 + 5 * kk + t2 + 8, 'ge'))
        if W2 in ('both', 'e1'): w2r.append((3, sW3 + 6 + 7 * kk + t3 + 11, 'ge'))
        return (w2r, kk + cu)
    if AII:   # (a-ii): 尾の形の補題は使えない。[d, d′] は高さ ≤ x+2（L₁ 基準 ≤ 3）なので len = d′ − d ≥ ⌈P_c/3⌉ − 1、[d, d′) は L₂ 基準 P_c − 2 + len
        if Pc < 9: return None
        lmin = max(4, -(-Pc // 3) - 1); jmin = 0
        tl2 = Pc - 2 + lmin; tl3 = Pc - 2 + 2 * lmin
    else:
        pr = [((Pc - 4 - 3 * j) // 5, j) for j in range(0, max(Pc, 0)) if Pc - 4 - 3 * j >= 5 and (Pc - 4 - 3 * j) % 5 == 0]
        if not pr: return None
        jmin = min(j for a, j in pr); lmin = min(3 + 2 * a + 2 * j for a, j in pr)
        tl2 = max(12, Pc - 2 + lmin); tl3 = max(17, Pc - 2 + 2 * lmin)
    sW2 = sum(2 - K[q] for q in range(0, n + 1)); sW3 = sum(3 - K[q] for q in range(0, n + 1))
    need2 = 4 + 5 * kk + tl2 + 8; need3 = 6 + 7 * kk + tl3 + 11
    w2r = []
    if W2 in ('both', 'e0') and not any(K[t] == 2 and sum(2 - K[q] for q in range(t, n + 1)) <= -need2 for t in range(n + 1)):
        w2r.append((2, -W2OFF + sW2 + need2, 'ge'))
    if W2 in ('both', 'e1') and not any(K[t] == 3 and sum(3 - K[q] for q in range(t, n + 1)) <= -need3 for t in range(n + 1)):
        w2r.append((3, sW3 + need3, 'ge'))
    return (w2r, kk + jmin)

def analyse(K):
    n = len(K) - 1
    area = sum(k - 1 for k in K)
    if MODE == 'r':
        if area < 4 or (area - 4) % 3: return None   # 逆順: A(W) = 4 + 3a
    elif area < (PLO + 1 if MODE == 'c' else PLO + 4): return None
    downs = [t for t in range(n) if K[t+1] == K[t] + 1]
    info = []
    for t in downs:
        h = K[t]
        r = next(q for q in range(t+1, n) if K[q] == h+1 and K[q+1] == h)
        base = h + 2
        inner = any(K[s] == base and sum(base - K[q] for q in range(s, r)) == -1 for s in range(0, r))
        S = 1 + sum(base - K[q] for q in range(0, r))
        dip = (K[t+2] == h)
        info.append(dict(t=t, h=h, r=r, inner=inner, S=S, dip=dip))
    # B の候補
    # L1: [σ, n] の面積ちょうど 2 となる σ（K[σ]=1）
    # c: x+1 への記録の up は d+2、窓の [σ, d) の面積 2。b: 記録の up は f_x、[σ, f_x) の面積 1
    sig1 = [s for s in range(n+1) if K[s] == 1 and sum(K[q]-1 for q in range(s, n+1)) == (2 if MODE == 'c' else 1)]
    b1 = None
    if sig1:
        s0 = min(sig1)
        b1 = next((d['t'] for d in info if d['h'] == 1 and d['t'] >= s0), None)
    # L2: 窓 [σ, n)、和 Σ(2−K) = −1
    sig2in = [s for s in range(n) if K[s] == 2 and sum(2 - K[q] for q in range(s, n)) == -1]
    Q = -1 - sum(2 - K[q] for q in range(0, n))   # s′ より前の [σ, 0) の L1 の時刻の数
    # (B を受ける W の下り, s′ 直前の L1 の下りの数, s′ より前の L1 の下りの総数の下限, D2(L2) が s′ より前にありうるか)
    b2opts = []
    first2 = next((d['t'] for d in info if d['h'] == 2), None)
    if Q >= 0 and first2 is not None: b2opts.append((first2, Q, 0, False))   # 窓が s′ より前から、[σ, s′) に L2 の下りなし
    if sig2in:
        s0 = min(sig2in)
        g = next((d['t'] for d in info if d['h'] == 2 and d['t'] >= s0), None)
        if g is not None: b2opts.append((g, 0, 0, False))
    b2opts.append((None, 0, max(Q, 0), True))    # s′ より前の L2 の下りが B を受ける（窓の L1 の時刻 ≥ Q）
    if not sig2in and Q != 0: b2opts.append((None, 0, 0, False))   # 証人なし（Q = 0 なら σ = s′−1 が必ず証人）
    # W_x（d+1 の窓、証人 L2、Σ_{[s_x, d)} (u − L2) = −3）: W の中に無ければ s′ より前の要求 (2, S_x)
    # b: [f_x, d] の x と x+1 の往復（k ≥ 1 回）が 5k + 2 を足す（d を含む）。k は面積から上限 (area − 10)/3
    ks = [0] if MODE == 'c' else list(range(1, (area - PLO - 1)//3 + 1))
    w2opts = []
    if MODE == 'r':
        # 逆順（d′ < d < τ）、中間が x と x+1 の往復だけ: d′ の前に a 回、d′ と d の間に b 回。
        # A(W) = 4 + 3a、W_x の目標 Σ_{[s_x, f_x)} (u − L2) = −(13 + 5a + 5b)、L1 の B は f_x の記録の up（窓の面積 1）
        a_ = (area - 4)//3
        wx_opts = []
        for b_ in range(0, BMAX + 1):
            tgt = -(13 + 5*a_ + 5*b_)
            sx_in = any(K[s2] == 2 and sum(2 - K[q] for q in range(s2, n+1)) == tgt for s2 in range(n+1))
            wx_opts.append([] if sx_in else [(2, -tgt + sum(2 - K[q] for q in range(0, n+1)))])
        ks = []
    if MODE != 'r': wx_opts = []
    for kk in ks:
        tgt = -3 if MODE == 'c' else -(5*kk + 3)
        sx_in = any(K[s2] == 2 and sum(2 - K[q] for q in range(s2, n+1)) == tgt for s2 in range(n+1))
        wx = [] if sx_in else [(2, -tgt + sum(2 - K[q] for q in range(0, n+1)))]
        if W2 and MODE in ('b', 'c'):
            wo = w2_option(K, n, area, kk)
            if wo is None: continue
        if not DPRIME:
            wx_opts.append(wx)
            if W2 and MODE in ('b', 'c'): w2opts.append(wo)
            continue
        # d′（x+1 の Type I の下り）の A: s′ は d′ の戻りの最早の証人なので Σ_{[s′, d′]} (u − L1) = −1、
        # つまり f_x 以降の寄与 P が W の面積 − 1 に等しい。P ∈ 3k + PBASE（tails.py で数え、本文で証明）
        P = area - 1
        if (P - 3*kk) in PBASE or (P - 3*kk) >= 18:
            wx_opts.append(wx)
            if W2 and MODE in ('b', 'c'): w2opts.append(wo)
    if not wx_opts: return None
    wx_req = None
    # lemB（LEMB=1、mode b/c）: L₂ の B は x への記録の up（mode c は時刻 d−1、mode b は f_x − 1、どちらも > s′）。c2 = [s′, それ) の L₂ より下の面積 − L₁ の時刻の数
    global C2
    C2 = (sum(max(0, K[q] - 2) for q in range(0, n)) - sum(1 for q in range(0, n) if K[q] == 1)) if (LEMB and MODE in ('b', 'c')) else None
    # 補題 D: W（と d より後）に L_{h+2} の下りが無ければ、s′ より前の L_h の D2 は L_{h+2} の単位を生む
    wlev = set(K[t] for t in range(n) if K[t+1] == K[t] + 1)
    implied = tuple(h for h in (1, 2, 3) if (h + 2) not in wlev)
    worst = None
    b1list = ([b1] if b1 is not None else [None])
    if AII and MODE == 'c':
        b1list = [None] + [d['t'] for d in info if d['h'] == 1]
    for b1use in b1list:   # 証人があれば必ず B
        for (b2use, q, t1, d2pre) in b2opts:
            # 各下りの払われ方: 内側の証人あり → A 確定。無し → A(要求) か 無払い。B は b1use/b2use だけ。
            free = [d for d in info if not d['inner']]
            for choice in itertools.product([0, 1], repeat=len(free)):   # 1 = s′ より前に証人（A）
                chosen = {d['t']: c for d, c in zip(free, choice)}
                units = 0; reqs = []; ok = True; uj = {j - 1: 0 for j in T2S}; jd2 = {j - 1: 0 for j in T2S}
                for d in info:
                    A = d['inner'] or chosen.get(d['t'], 0) == 1
                    B = (d['t'] == b1use) or (d['t'] == b2use)
                    if A and B:
                        if not d['dip'] and d['h'] not in T2S: ok = False; break    # Type II は T2S の高さだけ
                        u = 0
                    elif A or B: u = 1
                    else: u = 4
                    if d['h'] <= 5: units += u
                    if d['h'] in uj:
                        uj[d['h']] += u
                        if A and B: jd2[d['h']] += 1
                    if A and not d['inner'] and d['h'] + 2 <= HREQ: reqs.append((d['h'] + 2, d['S']))
                if not ok: continue
                need = K_NEED - units
                zero = (1,) + (() if d2pre else (2,))
                if T2J is None:
                    if w2opts:
                        tot = min(units + e + pre_bound(reqs + wr + w2 + EXTRA, zero, q, need - e, implied, t1, None, C2) for wr, (w2, e) in zip(wx_opts, w2opts))
                    else:
                        pb = min(pre_bound(reqs + wr + EXTRA, zero, q, need, implied, t1, None, C2) for wr in wx_opts) if need > 0 else 0
                        tot = units + pb
                else:
                    # c′: Type II j ごとに L_{j−1} で −2（補題 C で ≥ 0）か、Lemma TII で窓の外の下りを数えるか。全部の組み合わせの最大を取る
                    # g′（s′ − 2 の L₁ の下り、q ≥ 1）: L₁ の B が W の下りにあるか、L₁ の B がどこにも無いとき
                    # （b, c で W の右端に C1 の窓が無い: 窓が s′ より前から始まると W の面積が全部入って 1 や 2 にならない）、
                    # g′ は無払い（+3）か L₃ の証人 (3, 0)
                    gopts = [(0, [])]
                    nob1 = (b1 is None and not AII and MODE in ('b', 'c'))
                    if T2X and q and q >= 1 and (b1use is not None or nob1): gopts = [(0, [(3, 0)]), (3, [])]
                    tot = None
                    for C in itertools.product([0, 1], repeat=len(T2S)):
                        uu = units; ex = []
                        for j, cc in zip(T2S, C):
                            jm = j - 1
                            if cc == 0:
                                if 1 <= jm <= 5: uu -= 2
                            else:
                                if jm <= 1: uu -= uj[jm]   # j ≤ 2: W の L_{j−1} の下りは q の B 窓（f_{L_{j−2}} より前）に入りうる
                                if jm == 1 and L1FREE: uu += 1   # (B₁) は L₁ = x−1 ∉ T₁、Type II が L₂ だけなら D₂(L₁) = 0: Lemma TII の (1 − D₂) = 1
                                if T2X and jm >= 2:
                                    # Lemma TII: W の中の L_{jm} の下りは窓の外なので D₂ でも 1。D₂(L₂) = 0 と分かれば (1 − D₂) の 1
                                    uu += jd2[jm]
                                    if jm == 2 and jd2[jm] == 0 and not d2pre: uu += 1
                                if 1 <= jm <= 5: ex.append(jm)
                        exc = tuple(ex) if ex else None
                        pb = min(g3 + pre_bound(reqs + wr + gr + EXTRA, zero, q, K_NEED - uu - g3, implied, t1, exc) for wr in wx_opts for g3, gr in gopts) if K_NEED - uu > 0 else 0
                        tot = uu + pb if tot is None else max(tot, uu + pb)
                if worst is None or tot < worst[0]:
                    worst = (tot, units, reqs, b1use, b2use, q, t1, d2pre)
                if tot < K_NEED: return worst
    return worst

if __name__ == '__main__':
    W = walks(MAXD)
    print('形の数', len(W))
    bad = 0; checked = 0
    for K in W:
        if ONLY is not None and ' '.join(map(str, K)) not in ONLY: continue
        if MIND and sum(1 for t in range(len(K) - 1) if K[t + 1] == K[t] + 1) < MIND: continue
        res = analyse(K)
        if res is None: continue
        checked += 1
        if res[0] < K_NEED:
            bad += 1
            print('届かない', ' '.join(map(str, K)), '合計', res[0], 'W の単位', res[1], '要求', res[2], 'B', res[3:8])
    print('調べた形', checked, '届かない形', bad)
