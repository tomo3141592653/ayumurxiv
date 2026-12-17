"""(B₁) Case B(a) の (a-iii)（d より前に x からの別の下りがあり、f_x > s′、(d, d′) に x の下りなし）。bc_auto.py を W が x の高さに触れてよい形に広げたもの。
 f̃ = d より前に最後に x へ戻った時刻、W = [s′, f̃ − 1]（≤ x、両端 L₁、x の時刻を 1 つ以上含む）、[f̃, d) は x, x+1 の往復 k ≥ 0 回。
 x の下り（W の中）は単位に数え、B なし（τ の窓は f̃ 以後）、A は L₂ の証人。

元の説明: (B₁) Case B(c)（m(x) = 1, f_x = d, s′ < d）を機械的に確かめる。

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
MODE = 'a'
DPRIME = '--dprime' in sys.argv
import os as _os
PLO = int(_os.environ.get('PLO', '9'))
PBASE = {9, 14, 15} if '--gap' in sys.argv else set(range(PLO, 18))
SMAX = 12
FXPRE = '--fxpre' in sys.argv   # (a-iii-2): f_x < s′。s′ より前に x の下り h₀（非 D₂、1 単位）。s′ より前の梯子は使わない（0 と数える）。L₂ の B は無し（x への記録の up は s′ より前）
REV = '--rev' in sys.argv   # 逆順 d′ < d < τ、中間は往復だけ（a 回、b 回）
BMAX = 4
EXTRA = []   # fx_combo が尾の下りの要求を入れる
KS_ONLY = None   # fx_combo が尾の k に絞る
T2X = _os.environ.get('T2X') == '1'   # bc_auto と同じ（ladder_ilp の t2x、W の中の L_{jm} の D₂ も 1）
T2J = int(_os.environ['T2J']) if _os.environ.get('T2J') else None   # Type II の高さ L_j（bc_auto と同じ扱い）
FRESH = _os.environ.get('FRESH') == '1'   # 梯子 ILP に Lemma F′ を入れる
REVGE = int(_os.environ['REVGE']) if _os.environ.get('REVGE') else None   # 逆順で t ≥ REVGE をまとめて扱う
import os
REVT = tuple(int(v) for v in os.environ['REVT'].split(',')) if os.environ.get('REVT') else None   # 中間に x の谷: W_x の目標 −(13 + 5a + t)、t ∈ [REVT0, REVT1]
AII = '--aii' in sys.argv   # (d, d′) にも x の下り: 尾は P − 3k ≥ 9 だけ、k = 0 では L₁ の B はどの下りでもよい   # 'c': f_x = d、W = [s′, d−1] / 'b': f_x < d、W = [s′, f_x − 1]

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
        if k > 0: rec(path + [k-1], downs)
    rec([1], 0)
    return [K for K in out if (0 in K) or FXPRE or REV]

@functools.lru_cache(maxsize=None)
def ilp(reqs, zero, lastm1, implied=(), tot1=0, excl=None):
    if FXPRE:
        tm = {0: 1}
        if tot1: tm[1] = tot1
        best, _ = solve(list(reqs), zero, lastmin=({1: lastm1} if lastm1 else None), implied=implied, totmin=tm, Hmin=-1, count=[h for h in range(0, 6) if h != excl], fresh=FRESH, t2=T2J, outj=excl, t2x=T2X)
    else:
        best, _ = solve(list(reqs), zero, lastmin=({1: lastm1} if lastm1 else None), implied=implied, totmin=({1: tot1} if tot1 else None), count=[h for h in range(1, 6) if h != excl], fresh=FRESH, t2=T2J, outj=(excl if excl is not None and excl >= 1 else None), t2x=T2X)
    return best if best is not None else 10**6   # 実行不能 = その払われ方は起きない

def pre_bound(reqs, zero, lastm1, need, implied=(), tot1=0, excl=None):
    # lastm1（s′ の直前の ≥ L2 の区間にある L1 の下り）は、高さ L2 の要求（W_x）と同時には使わない
    # （W_x の証人がその区間の中にあると「最後の区間」の前提が崩れるため）
    reqs = sorted(set(reqs))
    if need <= 0: return need
    best = max(0 if excl == 1 else (lastm1 or 0), 0 if excl == 1 else (tot1 or 0), 1 if FXPRE and excl != 0 else 0)
    for use_last in ([True, False] if lastm1 else [False]):
        pool = [q for q in reqs if not (use_last and q[0] == 2)]
        for size in range(1, min(4, len(pool)) + 1):
            for sub in itertools.combinations(pool, size):
                v = ilp(tuple(sub), zero, lastm1 if use_last else 0, implied, tot1, excl)
                best = max(best, v)
                if best >= need: return best
    return best

def analyse(K):
    n = len(K) - 1
    area = sum(k - 1 for k in K)
    if REV:
        if area < 4 or (area - 4) % 3: return None
    elif area < PLO + 1: return None
    z = K.index(0) if 0 in K else n + 1   # f_x（最初に x に来た時刻）の W の中の位置
    downs = [t for t in range(n) if K[t+1] == K[t] + 1]
    info = []
    for t in downs:
        h = K[t]
        r = next((q for q in range(t+1, n) if K[q] == h+1 and K[q+1] == h), n if h == 0 else None)   # 最後の x の下りの戻りは f̃ − 1 → f̃
        base = h + 2
        inner = any(K[s] == base and sum(base - K[q] for q in range(s, r)) == -1 for s in range(0, r))
        S = 1 + sum(base - K[q] for q in range(0, r))
        dip = (K[t+2] == h) if t + 2 <= n else (h == 0)
        info.append(dict(t=t, h=h, r=r, inner=inner, S=S, dip=dip))
    # B の候補
    # L1: [σ, n] の面積ちょうど 2 となる σ（K[σ]=1）
    # c: x+1 への記録の up は d+2、窓の [σ, d) の面積 2。b: 記録の up は f_x、[σ, f_x) の面積 1
    def b1_for(target):
        sig1 = [s for s in range(n+1) if K[s] == 1 and sum(K[q]-1 for q in range(s, n+1)) == target]
        if not sig1: return None
        s0 = min(sig1)
        return next((d['t'] for d in info if d['h'] == 1 and d['t'] >= s0), None)
    b1k0 = b1_for(2); b1k1 = b1_for(1)
    # L2: 窓 [σ, n)、和 Σ(2−K) = −1
    e2 = z - 1   # x への記録の up の時刻（L₁ → x）
    sig2in = [s for s in range(e2) if K[s] == 2 and sum(2 - K[q] for q in range(s, e2)) == -1]
    Q = -1 - sum(2 - K[q] for q in range(0, e2))   # s′ より前の [σ, 0) の L1 の時刻の数
    # (B を受ける W の下り, s′ 直前の L1 の下りの数, s′ より前の L1 の下りの総数の下限, D2(L2) が s′ より前にありうるか)
    b2opts = []
    first2 = next((d['t'] for d in info if d['h'] == 2 and d['t'] < e2), None)
    if Q >= 0 and first2 is not None: b2opts.append((first2, Q, 0, False))   # 窓が s′ より前から、[σ, s′) に L2 の下りなし
    if sig2in:
        s0 = min(sig2in)
        g = next((d['t'] for d in info if d['h'] == 2 and s0 <= d['t'] < e2), None)
        if g is not None: b2opts.append((g, 0, 0, False))
    b2opts.append((None, 0, max(Q, 0), True))    # s′ より前の L2 の下りが B を受ける（窓の L1 の時刻 ≥ Q）
    if not sig2in and Q != 0: b2opts.append((None, 0, 0, False))   # 証人なし（Q = 0 なら σ = s′−1 が必ず証人）
    # W_x（d+1 の窓、証人 L2、Σ_{[s_x, d)} (u − L2) = −3）: W の中に無ければ s′ より前の要求 (2, S_x)
    # b: [f_x, d] の x と x+1 の往復（k ≥ 1 回）が 5k + 2 を足す（d を含む）。k は面積から上限 (area − 10)/3
    ks = list(range(0, (area - PLO - 1)//3 + 1))
    if KS_ONLY is not None: ks = [k_ for k_ in ks if k_ in KS_ONLY]
    if REV:
        a_ = (area - 4)//3
        wx_opts = []
        for b_ in (range(REVT[0], REVT[1] + 1) if REVT else range(0, BMAX + 1)):
            tgt = -(13 + 5*a_ + (b_ if REVT else 5*b_))
            sx_in = any(K[s2] == 2 and sum(2 - K[q] for q in range(s2, n+1)) == tgt for s2 in range(n+1))
            wx_opts.append((1, [] if sx_in else [(2, -tgt + sum(2 - K[q] for q in range(0, n+1)))]))   # kk = 1: L1 の B は面積 1 の窓
        if REVGE is not None:   # t ≥ REVGE をまとめて: W_x の要求を「S 以上」にゆるめる。W の中に証人がありうるなら要求なしも入れる
            tgt0 = -(13 + 5*a_ + REVGE)
            wx_opts = [(1, [(2, -tgt0 + sum(2 - K[q] for q in range(0, n+1)), 'ge')])]
            if any(K[s2] == 2 and sum(2 - K[q] for q in range(s2, n+1)) <= tgt0 for s2 in range(n+1)): wx_opts.append((1, []))
        ks = []
    if not REV: wx_opts = []
    for kk in ks:
        tgt = -(5*kk + 3)
        sx_in = any(K[s2] == 2 and sum(2 - K[q] for q in range(s2, n+1)) == tgt for s2 in range(n+1))
        wx = [] if sx_in else [(2, -tgt + sum(2 - K[q] for q in range(0, n+1)))]
        if not DPRIME:
            wx_opts.append((kk, wx)); continue
        # d′（x+1 の Type I の下り）の A: s′ は d′ の戻りの最早の証人なので Σ_{[s′, d′]} (u − L1) = −1、
        # つまり f_x 以降の寄与 P が W の面積 − 1 に等しい。P ∈ 3k + PBASE（tails.py で数え、本文で証明）
        P = area - 1
        if (P - 3*kk) in PBASE or (P - 3*kk) >= 18:
            wx_opts.append((kk, wx))
    if not wx_opts: return None
    wx_req = None
    # 補題 D: W（と d より後）に L_{h+2} の下りが無ければ、s′ より前の L_h の D2 は L_{h+2} の単位を生む
    wlev = set(K[t] for t in range(n) if K[t+1] == K[t] + 1)
    implied = tuple(h for h in (1, 2, 3) if (h + 2) not in wlev)
    worst = None
    for kk, wxr in wx_opts:
     b1 = b1k0 if kk == 0 else b1k1
     b1list = ([b1] if b1 is not None else [None])
     if AII and kk == 0:
         b1list = [None] + [d['t'] for d in info if d['h'] == 1]
     if FXPRE and None not in b1list: b1list = b1list + [None]
     for b1use in b1list:   # 証人があれば必ず B
        for (b2use, q, t1, d2pre) in ([(None, 0, 0, False)] if FXPRE else b2opts):
            # 各下りの払われ方: 内側の証人あり → A 確定。無し → A(要求) か 無払い。B は b1use/b2use だけ。
            free = [d for d in info if not d['inner']]
            for choice in itertools.product([0, 1], repeat=len(free)):   # 1 = s′ より前に証人（A）
                chosen = {d['t']: c for d, c in zip(free, choice)}
                units = 0; reqs = []; ok = True; uj = 0; jd2 = 0
                for d in info:
                    A = d['inner'] or chosen.get(d['t'], 0) == 1
                    B = (d['t'] == b1use) or (d['t'] == b2use)
                    if A and B:
                        if not d['dip'] and d['h'] != T2J: ok = False; break    # Type II は T2J の高さだけ
                        u = 0
                    elif A or B: u = 1
                    else: u = 4
                    if d['h'] <= 5: units += u
                    if T2J is not None and d['h'] == T2J - 1:
                        uj += u
                        if A and B: jd2 += 1
                    if A and not d['inner'] and d['h'] + 2 <= 5: reqs.append((d['h'] + 2, d['S']))
                if not ok: continue
                need = K_NEED - units
                zero = (-1, 0) if FXPRE else (1,) + (() if d2pre else (2,))
                if T2J is None:
                    pb = pre_bound(reqs + wxr + EXTRA, zero, q, need, implied, t1) if need > 0 else 0
                    tot = units + pb
                else:
                    jm = T2J - 1   # c′ が −2 になる高さ（0 = x）
                    u1 = units - 2
                    u2 = units - (uj if jm <= 1 else 0)   # j ≤ 2: W の L_{j−1} の下りは q の B 窓に入りうる
                    if T2X and jm >= 2: u2 += jd2   # 窓の外の下りは D₂ でも 1（Lemma TII）
                    pb1 = pre_bound(reqs + wxr + EXTRA, zero, q, K_NEED - u1, implied, t1) if K_NEED - u1 > 0 else 0
                    pb2 = pre_bound(reqs + wxr + EXTRA, zero, q, K_NEED - u2, implied, t1, jm) if K_NEED - u2 > 0 else 0
                    tot = max(u1 + pb1, u2 + pb2)
                if worst is None or tot < worst[0]:
                    worst = (tot, units, reqs + wxr, b1use, b2use, q, t1, d2pre, kk)
                if tot < K_NEED: return worst
    return worst

if __name__ == '__main__':
    W = walks(MAXD)
    print('形の数', len(W))
    bad = 0; checked = 0
    for K in W:
        res = analyse(K)
        if res is None: continue
        checked += 1
        if res[0] < K_NEED:
            bad += 1
            print('届かない', ' '.join(map(str, K)), '合計', res[0], 'W の単位', res[1], '要求', res[2], 'B', res[3:8])
    print('調べた形', checked, '届かない形', bad)
