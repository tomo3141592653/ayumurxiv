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
BMAX = int(_os.environ.get('BMAX', '4')) if '_os' in dir() else 4
EXTRA = []   # fx_combo が尾の下りの要求を入れる
KS_ONLY = None   # fx_combo が尾の k に絞る
T2X = _os.environ.get('T2X') == '1'   # bc_auto と同じ（ladder_ilp の t2x、W の中の L_{jm} の D₂ も 1）
T2S = tuple(sorted(int(t) for t in _os.environ['T2J'].split(','))) if _os.environ.get('T2J') else ()   # Type II の高さ（bc_auto と同じ扱い、複数ならカンマ区切り）
T2J = T2S if T2S else None
FRESH = _os.environ.get('FRESH') == '1'
BANDLO = int(_os.environ.get('BANDLO', '5'))   # (C) の帯の下端 x − BANDLO（既定 5。帯を広げる案では 6）
W2 = _os.environ.get('W2', '')   # (C) Case A (b): W₂ の要求と (C) の x+1 の単位（bc_auto と同じ w2_option、(a-iii) だけ。--rev・--aii・--fxpre では使わない）
CNTX1 = _os.environ.get('CNTX1') == '1'   # (C): s′ より前の x+1 の下りも数える（D₂(x+1) = d′ は s′ より後）
ORDO = __import__('os').environ.get('ORDO') == '1'   # 順序 O の W₂ の尾
NOWX = _os.environ.get('NOWX') == '1'
W2OFF = int(__import__('os').environ.get('W2OFF', '0'))   # 最小でない W₂: e₀ の要求を 1 下げる（[s₂, r₀) ≥ 3）
LEMB = _os.environ.get('LEMB') == '1'   # Type I D₂ の Lemma B（L₂ の B は x への記録の up、時刻 e2 = W の中で最初に x に来る直前 > s′）
HREQ = int(_os.environ.get('HREQ', '5'))
C2 = None   # 梯子 ILP に Lemma F′ を入れる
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
def ilp(reqs, zero, lastm1, implied=(), tot1=0, excl=None, c2=None):
    if FXPRE:
        tm = {0: 1}
        if tot1: tm[1] = tot1
        best, _ = solve(list(reqs), zero, H=max(5, HREQ), lastmin=({1: lastm1} if lastm1 else None), implied=implied, totmin=tm, Hmin=-1, count=[h for h in range(-1 if CNTX1 else 0, BANDLO + 1) if excl is None or h not in excl], fresh=FRESH, t2=T2J, outj=excl, t2x=T2X)
    else:
        if _os.environ.get('ILPV'): print('ILP 要求', reqs, 'zero', zero, 'lastm1', lastm1, 'implied', implied, 'tot1', tot1, 'excl', excl, 'c2', c2)
        best, _ = solve(list(reqs), zero, verbose=bool(_os.environ.get('ILPV')), H=max(5, HREQ), lastmin=({1: lastm1} if lastm1 else None), implied=implied, totmin=({1: tot1} if tot1 else None), count=[h for h in range(1, BANDLO + 1) if excl is None or h not in excl], fresh=FRESH, t2=T2J, outj=(tuple(e for e in excl if e >= 1) or None) if excl is not None else None, t2x=T2X, lemB=(dict(c2=c2, l3=True, gen=(_os.environ.get('LEMBG') == '1')) if (c2 is not None and FRESH) else None))
    return best if best is not None else 10**6   # 実行不能 = その払われ方は起きない

def pre_bound(reqs, zero, lastm1, need, implied=(), tot1=0, excl=None, c2=None):
    # lastm1（s′ の直前の ≥ L2 の区間にある L1 の下り）は、高さ L2 の要求（W_x）と同時には使わない
    # （W_x の証人がその区間の中にあると「最後の区間」の前提が崩れるため）
    reqs = sorted(set(reqs))
    if need <= 0: return need
    ex1 = excl is not None and 1 in excl; ex0 = excl is not None and 0 in excl
    best = max(0 if ex1 else (lastm1 or 0), 0 if ex1 else (tot1 or 0), 1 if FXPRE and not ex0 else 0)
    for use_last in ([True, False] if lastm1 else [False]):
        pool = [q for q in reqs if not (use_last and q[0] == 2)]
        for size in range(1, min(4, len(pool)) + 1):
            for sub in itertools.combinations(pool, size):
                v = ilp(tuple(sub), zero, lastm1 if use_last else 0, implied, tot1, excl, c2)
                best = max(best, v)
                if best >= need: return best
    return best

CBR = int(_os.environ.get('CBR', '4'))
EAPW = _os.environ.get('EAPW') == '1'   # e が A で払われる枝（補題 E の A 側）だけを数える
PATHC = _os.environ.get('PATHC') == '1'   # d′ 以後の道の費用（cb_pathcost3.json、順序 1・2 の小さい方、表に無い R は 0）
_PC = None
def pathcost(R):
    global _PC
    if _PC is None:
        import json
        _PC = json.load(open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), 'cb_pathcost3.json')))
    return min(_PC[o].get(str(R), 0) for o in ('1', '2'))   # (C) Case B: R = Σ_{[d′, d₂+1)} (u − x) の下限（順序 2 の最短 x+1, x, x+1, x+2 で 4、順序 1 は 9）

OSC = _os.environ.get('OSC') == '1'
def osc_options(K, n, kk):
    """[f̃, d) の往復 kk 回の x+1 の下り（i 本目、戻りは f̃ + 2i）の払われ方の選択肢。各要素は (足す要求, 足す単位)。
    A の証人は高さ L₁。[f̃, 戻り) の L₁ 基準の和は 3i（最後の i = kk は d, d+1 を含んで 3kk + 1）。W の中の L₁ の時刻 q が証人なら Σ_{t≥q}(K[t]−1) = 3i + 1（追加なし）。
    s′ より前が証人なら Σ_{[s, s′)} (u − L₁) = S_i = Σ_W(K−1) − 3i − 1（要求 (1, −S_i)。(a-iii) は前置きが L₁ 以下なので S_i ≤ 0 のときだけ）。
    どれも無ければ払われない（1 単位のところ 4、+3）。B は d′ が取る（τ₁ の窓の最初の x+1 の下り）。"""
    tot = sum(K[t] - 1 for t in range(n + 1)); per = []
    for i in range(1, kk + 1):
        c = 3 * i + (1 if i == kk else 0)   # 最後の往復の戻りは d の後（d が x、d+1 が L₁ で +1）
        if any(K[q] == 1 and sum(K[t] - 1 for t in range(q, n + 1)) == c + 1 for q in range(n + 1)):
            per.append([((), 0)]); continue
        Si = tot - c - 1; o = [((), 3)]
        if FXPRE or Si <= 0: o.append((((1, -Si),), 0))
        per.append(o)
    out = []
    for combo in itertools.product(*per):
        out.append((tuple(r for rr, _ in combo for r in rr), sum(e for _, e in combo)))
    return out
def _osc_mul(base, K, n, kk):
    if not OSC: return base
    return ('multi', [(list(base[0]) + list(r), base[1] + e) for r, e in osc_options(K, n, kk)])
def cb_option(K, n, area, kk):
    """(C) Case B（s₂ < T₁）を (a-iii) の枠で: s′ より前は x に届かない（f_x > s′）ので s₂ は W の中の x の時刻 q。
    [q, d₂+1) の x 基準の和 = −Σ_{t≥q} K[t] + kk + (3a + j − 1) + R = −1（R ≥ CBR、ループは R を上げるだけ、x より下は T₁ 後で単位）。
    そういう q と尾 (a, j) が無ければ Case B にならない（None）。あれば要求は足さず、(C) の x+1 の単位 kk + j_min を返す。"""
    Pc = area - 1 - 3 * kk
    pr = [((Pc - 4 - 3 * j) // 5, j) for j in range(0, max(Pc, 0)) if Pc - 4 - 3 * j >= 5 and (Pc - 4 - 3 * j) % 5 == 0]
    if not pr: return None
    ok = [(a, j) for a, j in pr if any(K[q] == 0 and sum(K[t] for t in range(q, n + 1)) >= kk + 3 * a + j + CBR for q in range(n + 1))]
    if EAPW:   # 12/10: e = τ₀+1 が A で払われる枝だけ。(a-iii) では s′ より前が x に届かないので t₁ の証人は W の中の x の時刻 q で、ΣK_{≥q} = kk + 3 + r（r = a から t₁ までの x への往復の数、0..j）
        ok = [(a, j) for a, j in ok if any(K[q] == 0 and 0 <= sum(K[t] for t in range(q, n + 1)) - kk - 3 <= j for q in range(n + 1))]
        if not ok: return None
    e = kk + min(j for a, j in pr)
    if ok:                                      # s₂ が W の中に立ちうる: 要求なし。R が決まるので d′ 以後の道の費用を足す（その最小）
        cs = []
        for a, j in ok:
            for q in range(n + 1):
                if K[q] != 0: continue
                R = sum(K[t] for t in range(q, n + 1)) - kk - 3 * a - j
                if R < CBR: continue
                cs.append(kk + j + (pathcost(R) if PATHC else 0))
        return _osc_mul(([], min(cs)), K, n, kk)
    if not FXPRE: return None                   # (a-iii): s′ より前は x に届かない
    # f_x < s′: s₂ が前置きの x の時刻。Σ_{[s₂, s′)} (u − x) = −S₀、S₀ = 1 − ΣK + kk + (3a + j − 1) + R（最小で置き、大きい方は共有ずらし）
    S0 = 1 - sum(K[t] for t in range(n + 1)) + kk + min(3 * a + j for a, j in pr) - 1 + CBR
    return _osc_mul(([(0, S0, 'sh', 1, 0)], e), K, n, kk)

def w2_option(K, n, area, kk):
    """(C) Case A (b): W₂ の払われた下りの s′ より前の証人の要求と、(C) が数える x+1 の下りの数（往復 kk 本 + 尾の j_min）。
    [f_x, d) は x, x+1 の往復 kk 回（L₂ 基準 5kk、L₃ 基準 7kk）、[d, d′] は P_c = P − 3kk = 5a + 3j + 4（a ≥ 1）、len = 3 + 2a + 2j、
    [d, d′) の和は L₂ 基準 P_c − 2 + len、L₃ 基準 + len。[d′, s₂) ≥ 8 / 11。W の中に証人が立ちうるなら要求は入れない。
    尾の形が無ければ None。"""
    Pc = area - 1 - 3 * kk
    if ORDO:   # 順序 O（d < d′ < τ、T₁ = τ）: [d, d′] は ≤ x+1 なので len ≥ ⌈(P_c − 1)/2⌉。[d′, τ) ≥ 5 / 7（x より 3 段以上の谷が無い場合）
        if Pc < 4: return None
        lmin = max(1, -(-(Pc - 1) // 2))
        tl2 = Pc - 2 + lmin + 5; tl3 = Pc - 2 + 2 * lmin + 7
        sW2 = sum(2 - K[q] for q in range(0, n + 1)); sW3 = sum(3 - K[q] for q in range(0, n + 1))
        w2r = []
        if W2 in ('both', 'e0'): w2r.append((2, -W2OFF + sW2 + 4 + 5 * kk + tl2 + 8, 'ge'))
        if W2 in ('both', 'e1'): w2r.append((3, sW3 + 6 + 7 * kk + tl3 + 11, 'ge'))
        return (w2r, kk)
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
            wx_opts.append((1, [] if (sx_in or NOWX) else [(2, -tgt + sum(2 - K[q] for q in range(0, n+1)))], (('t', a_, b_) if REVT else (a_, b_))))   # kk = 1（NOWX: W_x の要求を使わない緩和）: L1 の B は面積 1 の窓
        if REVGE is not None:   # t ≥ REVGE をまとめて: W_x の要求を「S 以上」にゆるめる。W の中に証人がありうるなら要求なしも入れる
            tgt0 = -(13 + 5*a_ + REVGE)
            wx_opts = [(1, [(2, -tgt0 + sum(2 - K[q] for q in range(0, n+1)), 'ge')], (('t', a_, REVGE) if REVT else (a_, -(-REVGE // 5))))]
            if any(K[s2] == 2 and sum(2 - K[q] for q in range(s2, n+1)) <= tgt0 for s2 in range(n+1)): wx_opts.append((1, [], (('t', a_, REVGE) if REVT else (a_, -(-REVGE // 5)))))
        ks = []
    if not REV: wx_opts = []
    for kk in ks:
        tgt = -(5*kk + 3)
        sx_in = any(K[s2] == 2 and sum(2 - K[q] for q in range(s2, n+1)) == tgt for s2 in range(n+1))
        wx = [] if sx_in else [(2, -tgt + sum(2 - K[q] for q in range(0, n+1)))]
        if not DPRIME:
            wx_opts.append((kk, wx, None)); continue
        # d′（x+1 の Type I の下り）の A: s′ は d′ の戻りの最早の証人なので Σ_{[s′, d′]} (u − L1) = −1、
        # つまり f_x 以降の寄与 P が W の面積 − 1 に等しい。P ∈ 3k + PBASE（tails.py で数え、本文で証明）
        P = area - 1
        if (P - 3*kk) in PBASE or (P - 3*kk) >= 18:
            wx_opts.append((kk, wx, None))
    if not wx_opts: return None
    wx_req = None
    # 補題 D: W（と d より後）に L_{h+2} の下りが無ければ、s′ より前の L_h の D2 は L_{h+2} の単位を生む
    wlev = set(K[t] for t in range(n) if K[t+1] == K[t] + 1)
    implied = tuple(h for h in (1, 2, 3) if (h + 2) not in wlev)
    worst = None
    global C2
    C2 = (sum(max(0, K[q] - 2) for q in range(0, e2)) - sum(1 for q in range(0, e2) if K[q] == 1)) if (LEMB and not REV and not FXPRE and not AII) else None
    useW2 = bool(W2) and not REV and not AII   # FXPRE も尾は (a-iii) と同じ（(d, d′) に x の下りなし）
    for kk, wxr, rb in wx_opts:
     if REV and W2:
         # 逆順 (C) Case A (b): [f_x, d) は (x, x+1) が a+b+2 回（L₂ 基準 5、L₃ 基準 7 ずつ）、[d, τ₀) ≥ 5 / 8（d, L₁, x, …、(d+2, τ₀) に x の下りが無い場合）、
         # [τ₀ = T₁, s₂) ≥ 8 / 11。(C) の単位は往復の x+1 の下りのうち d′ 以外の a+b+1 本。
         if rb is None: continue
         sW2 = sum(2 - K[q] for q in range(0, n + 1)); sW3 = sum(3 - K[q] for q in range(0, n + 1))
         w2r = []
         if rb[0] == 't':   # 真ん中に谷（REVT）: [f_x, d) は L₂ 基準 10 + 5a + t、L₃ 基準はそれ + 長さ（≥ 2(a+2)）、(C) の単位 ≥ a + 1
             _, ra, rt = rb
             if W2 in ('both', 'e0'): w2r.append((2, -W2OFF + sW2 + 4 + 10 + 5 * ra + rt + 5 + 8, 'ge'))
             if W2 in ('both', 'e1'): w2r.append((3, sW3 + 6 + 10 + 5 * ra + rt + 2 * (ra + 2) + 8 + 11, 'ge'))
             wo = (w2r, ra + 1); useW2 = True
         else:
             ra, rbb = rb
             _eq = _os.environ.get('REVEQ')   # 'o2,o3': 道を固定したときの等号の要求（最短の和 + ずらし）
             _parts = _eq.split(',') if _eq else []
             _o2, _o3 = (int(_parts[0]), int(_parts[1])) if _eq else (0, 0)
             _k = () if (_eq and 'ge' not in _parts) else ('ge',)   # 'o2,o3,ge': ずらし以上をまとめて
             if 'sh' in _parts:   # 'o2,o3,sh': [τ₀, s₂) が x+2 以上の寄り道一つ（L₂ 基準 +E、L₃ 基準 +E+ℓ、E ≥ 4ℓ）だけを足した道
                 _k = ('sh', 1, 0); _k3 = ('sh', 1, 1)
             else: _k3 = _k
             if W2 in ('both', 'e0'): w2r.append((2, -W2OFF + sW2 + 4 + 5 * (ra + rbb + 2) + 5 + 8 + _o2) + _k)
             if W2 in ('both', 'e1'): w2r.append((3, sW3 + 6 + 7 * (ra + rbb + 2) + 8 + 11 + _o3) + _k3)
             wo = (w2r, ra + rbb + 1); useW2 = True
     if useW2 and not REV:
         wo = cb_option(K, n, area, kk) if W2 == 'cb' else w2_option(K, n, area, kk)
         if wo is None: continue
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
                units = 0; reqs = []; ok = True; uj = {j - 1: 0 for j in T2S}; jd2 = {j - 1: 0 for j in T2S}
                for d in info:
                    A = d['inner'] or chosen.get(d['t'], 0) == 1
                    B = (d['t'] == b1use) or (d['t'] == b2use)
                    if A and B:
                        if not d['dip'] and d['h'] not in T2S: ok = False; break    # Type II は T2S の高さだけ
                        u = 0
                    elif A or B: u = 1
                    else: u = 4
                    if d['h'] <= BANDLO: units += u
                    if d['h'] in uj:
                        uj[d['h']] += u
                        if A and B: jd2[d['h']] += 1
                    if A and not d['inner'] and d['h'] + 2 <= HREQ: reqs.append((d['h'] + 2, d['S']))
                if not ok: continue
                need = K_NEED - units
                zero = (-1, 0) if FXPRE else (1,) + (() if d2pre else (2,))
                if T2J is None:
                    if useW2:
                        tot = None
                        for w2r, e in (wo[1] if wo[0] == 'multi' else [wo]):
                            tt = units + e + pre_bound(reqs + wxr + w2r, zero, q, need - e, implied, t1, None, C2)
                            tot = tt if tot is None else min(tot, tt)
                    else:
                        pb = pre_bound(reqs + wxr + EXTRA, zero, q, need, implied, t1) if need > 0 else 0
                        tot = units + pb
                else:
                    # Type II j ごとに c′(L_{j−1}) を −2 で数えるか Lemma TII で数えるか、全部の組み合わせの最大（0 = x）
                    tot = None
                    for C in itertools.product([0, 1], repeat=len(T2S)):
                        uu = units; ex = []
                        for j, cc in zip(T2S, C):
                            jm = j - 1
                            if cc == 0:
                                uu -= 2
                            else:
                                if jm <= 1: uu -= uj[jm]   # j ≤ 2: W の L_{j−1} の下りは q の B 窓に入りうる
                                if T2X and jm >= 2: uu += jd2[jm]   # 窓の外の下りは D₂ でも 1（Lemma TII）
                                ex.append(jm)
                        exc = tuple(ex) if ex else None
                        pb = pre_bound(reqs + wxr + EXTRA, zero, q, K_NEED - uu, implied, t1, exc) if K_NEED - uu > 0 else 0
                        tot = uu + pb if tot is None else max(tot, uu + pb)
                if worst is None or tot < worst[0]:
                    worst = (tot, units, reqs + wxr, b1use, b2use, q, t1, d2pre, kk)
                if tot < K_NEED: return worst
    return worst

if __name__ == '__main__':
    W = walks(MAXD)
    print('形の数', len(W))
    bad = 0; checked = 0
    ONLYS = set(l.strip() for l in open(_os.environ['ONLY'])) if _os.environ.get('ONLY') else None
    for K in W:
        if ONLYS is not None and ' '.join(map(str, K)) not in ONLYS: continue
        res = analyse(K)
        if res is None: continue
        checked += 1
        if res[0] < K_NEED:
            bad += 1
            print('届かない', ' '.join(map(str, K)), '合計', res[0], 'W の単位', res[1], '要求', res[2], 'B', res[3:8])
    print('調べた形', checked, '届かない形', bad)
