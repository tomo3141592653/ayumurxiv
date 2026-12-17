"""梯子の数え上げを整数計画で確かめる（緩和なので、最小が K 以上ならそのまま証明になる）。

設定: 時刻 T で高さ L1、T より前は ≤ L1。要求 (j, S) は「T より前の高さ L_j の時刻 w で Σ_{[w,T)} (u − L_j) = −S」。
T より前の高さ L1..L5 の下りの単位の合計の最小を求める（単位 = 下り − その高さの D2（高々 1、深い谷の入口は D2 にならない））。

使う事実（実際の歩みは全部みたす）:
 (E) 要求ごとに Σ_h (2(h − j) + 1) m_h([w, T)) = S + (j−1)(j−2)/2（窓の面積の公式と L0）。h ≥ 6 はまとめて A_deep = Σ(2h+1) m_h ≥ 13 N_deep。
 (C) 区間 [p_k, p_{k+1})（端の高さ a, b）で、a ≤ h < b なら L_h の下りがある。max(a,b) 以下の L_{h+1} に下りがあれば L_h にもある。
     min(a,b) より上の L_h に下りがあれば、L_{h+1}, …, L_{min−1} にもある（戻るため）。
 (D) 区間の始まりが L_h 以上（a ≤ h）で、その区間に L_{h+1} の下りがあれば、L_h の下りの一本は深い谷の入口で D2 でない。
     区間の終わりが L_{h+2} 以下（h ≤ b − 2）で L_h に下りがあれば、最後の L_h の下りは深い入口（L1.2）。
 (A) 高さごとに D2 は高々 1（delta で 0 と分かっている高さは 0）。
要求の時刻の順は全部の並べ方を試す。

python3 ladder_ilp.py "3:4 4:7 4:10 5:10" --zero 1,2 [--K 5]
"""
import os as _osl
_NOOWN = _osl.environ.get('LEMBG_NOOWN') == '1'
import sys, itertools
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds

LAST = None
STOPS = []   # 打ち切りになった MILP の (status, 使った下界)
SHK = int(__import__('os').environ.get('SHK', '4'))   # 'sh' の要求で E ≥ SHK·ℓ

_SOLVER = _osl.environ.get('LADDER_SOLVER', 'cpsat')
_CPSAT_UB = 10**8   # 上限の無い変数の上限（面積 Ad ≤ M² = 40000 なので届かない）
# 谷ごとの D₂ の B 払いの行（_valley_rows）。VALLEY=0 で元の ladder_ilp_rec と同じ、1 で相の分配と窓の和（＋下の旗の行）
VALLEY = int(_osl.environ.get('VALLEY', '1'))
VALLEY_END = _osl.environ.get('VALLEY_END', '1') == '1'   # 端点条件（谷の中・往復の中の端点の高さ）
VALLEY_ENT = _osl.environ.get('VALLEY_ENT', '1') == '1'   # セルの W・S の部分の p より下の下りには、同じ部分の中に p からの入口が要る
VALLEY_X = _osl.environ.get('VALLEY_X', '0') == '1'       # 試し: 隣の高さ i, i+1 の相の分配を、共通の段 i のセルの中の時刻順でつなぐ
VALLEY_MIN = int(_osl.environ.get('VALLEY_MIN', '0'))   # 行を置く一番上の高さ（L 番号）。既定は e+2
VALLEY_LEVELS = tuple(int(t) for t in _osl.environ.get('VALLEY_LEVELS', '').split(',') if t)   # 空なら全部
OBJ_UB = _osl.environ.get('OBJ_UB')   # 目的値 ≤ OBJ_UB を課す（実行不能の判定用。課すと各並びは実行不能か実行可能かになる）


class _Res:
    pass


def _cpsat(c, A, lo, hi, lb, ub):
    """同じ整数計画を OR-tools CP-SAT で厳密に解く（係数は全部整数。12/9: HiGHS は big-M の行で、presolve の有無どちらでも
    「最適」と言いながら本当の最小を取りこぼした）。戻り値は scipy の milp と同じ形（status 0 最適 / 2 実行不能、fun、x）。"""
    from ortools.sat.python import cp_model
    md = cp_model.CpModel()
    n = len(c)
    X = [md.NewIntVar(int(lb[i]), int(ub[i]) if np.isfinite(ub[i]) else _CPSAT_UB, f'x{i}') for i in range(n)]
    for a, l, u in zip(A, lo, hi):
        nz = np.nonzero(a)[0]
        for i in nz:
            if a[i] != int(a[i]): raise ValueError(f'整数でない係数 {a[i]}')
        e = sum(int(a[i]) * X[i] for i in nz)
        if np.isfinite(l) and np.isfinite(u) and l == u:
            md.Add(e == int(round(l)))
        else:
            if np.isfinite(l): md.Add(e >= int(np.ceil(l - 1e-9)))
            if np.isfinite(u): md.Add(e <= int(np.floor(u + 1e-9)))
    for i in range(n):
        if c[i] != int(c[i]): raise ValueError(f'整数でない目的の係数 {c[i]}')
    md.Minimize(sum(int(c[i]) * X[i] for i in range(n) if c[i]))
    sv = cp_model.CpSolver(); sv.parameters.num_workers = int(_osl.environ.get('LADDER_WORKERS', '1'))
    st = sv.Solve(md)
    r = _Res()
    if st == cp_model.OPTIMAL:
        r.status = 0; r.fun = sv.ObjectiveValue(); r.x = np.array([sv.Value(v) for v in X], dtype=float)
    elif st == cp_model.INFEASIBLE:
        r.status = 2; r.fun = None; r.x = None
    else:
        r.status = 1; r.fun = None; r.x = None; r.mip_dual_bound = sv.BestObjectiveBound()
    return r


def _record_rows(lev, start, stop, g, Hmin, H, M):
    # t < p_start では u_t < L_g。対象は [p_start, p_stop)。
    e = max(1, Hmin, lev[stop])
    if lev[start] < g:
        raise ValueError("record の始点が指定した L_g より高い")
    if g - e < 4:
        return
    ks = range(start, stop)
    stages = range(e, g + 2)
    inf = float("inf")

    def hit(s, k): return ('rhit', s, k)
    def part(j, s, k): return ('rpart', j, s, k)
    def mass(j, s): return [(part(j, s, k), 1) for k in ks]

    # hit(s,k) は p_k までに L_s に到達したか（p_k を含む）。
    for k in range(start, stop + 1):
        for s in range(e, g + 1):
            y = hit(s, k)
            if k == start or lev[k] <= s:
                b = int(lev[k] <= s)
                yield [(y, 1)], b, b
            if k < stop:
                yn = hit(s, k+1)
                yield [(y, 1), (yn, -1)], -inf, 0
                if lev[k+1] > s:
                    # この区間で初到達し、それより低く終わるなら下りが要る。
                    yield [(yn, 1), (y, -1), (('m', s, k), -1)], -inf, 0
            if s < g:
                yield [(y, 1), (hit(s+1, k), -1)], -inf, 0

    # s=g+1 は F_{L_g} より前、s=e は F_{L_e} 以後の末尾。
    for k in ks:
        for j in [*range(e, H+1), 'Nd', 'Ad']:
            shallow = isinstance(j, int)
            parent = ('m', j, k) if shallow else (j, k)
            cells = []
            for s in stages:
                if shallow and s != e and j < s:
                    continue  # 次の高さにまだ初到達していない
                x = part(j, s, k)
                cells.append((x, 1))
                if j == 'Ad':
                    d = part('Nd', s, k)
                    yield [(x, 1), (d, -(2*H+3))], 0, inf
                    yield [(x, 1), (d, -M**3)], -inf, 0
                    continue
                if s <= g:
                    yield [(x, 1), (hit(s, k+1), -M)], -inf, 0
                if s > e:
                    yield [(x, 1), (hit(s-1, k), M)], -inf, M
            yield cells + [(parent, -1)], 0, 0

    # 各段は L_s から始まる。そこより深い下りには入口が要る。
    limit = len(ks)*M
    for s in range(e, g+1):
        for j in range(s, H+1):
            below = j+1 if j < H else 'Nd'
            yield mass(below, s) + [(n, -limit) for n, _ in mass(j, s)], -inf, 0

    def area(c, ss):
        terms = []
        for s in ss:  # 以下の呼び出しでは s <= c
            for k in ks:
                terms.extend((part(j, s, k), 2*(j-c)+1) for j in range(c, H+1))
                terms.extend([(part('Ad', s, k), 1), (part('Nd', s, k), -2*c)])
        return terms

    # D₂ の B 払いは L_{h−2} への記録の上りから来るので、D₂ の下りは F(L_{h−2}) より前（段 s ≥ h−1）にある
    for h in range(e+2, H+1):
        if h - 1 > g + 1: continue
        yield [(('D2', h), 1)] + [(n, -1) for s in range(max(e, h-1), min(h, g+1)+1) for n, _ in mass(h, s)], -inf, 0

    for i in range(e+2, g-1):
        R, A, B = [(name, i) for name in ('rfold', 'rA', 'rB')]
        yield mass(i, i) + [(R, -1)], 0, inf
        yield mass(i, i) + [(R, -limit)], -inf, 0
        yield [(A, 1), (R, -1)], -inf, 0
        yield [(B, 1), (R, -1)], -inf, 0

        b = i + 2  # 物理高さ h-2 の L 番号
        yield area(b, range(i, b+1)) + [(n, 3) for n, _ in mass(b, i)] + [(A, -4)], 0, inf
        diff = area(i, (i-1, i)) + [(n, -1) for n, _ in mass(i-1, i-1)]
        cap = 1 + len(ks)*(M**3 + M*(H-i+1)**2 + M)
        yield diff + [(B, cap)], -inf, 1 + cap
        yield diff + [(B, -cap)], 1 - cap, inf

        # 既存 D2 は全要求区間の変数なので、左辺の m も全要求区間。
        units = [(('m', i, k), 1) for k in range(len(lev)-1)] + [(('D2', i), -1)]
        for pay in (A, B):
            yield units + [(R, -1), (pay, 1)], 0, inf
        # （rBD: B の窓の等式を折り返しでない D₂ にも課す行は不健全だったので外した。lemmas.md 12/13 23:1x）
        # 払われない折り返しは D₀（4 単位）。目的の m − D₂ は 1 しか数えないので差の 3 を rU で足す（4D₀+D₁ ≥ m − D₂ + 3·rU）
        U = ('rU', i)
        yield [(U, 1), (R, -1), (A, 1), (B, 1)], 0, inf

    if VALLEY:
        yield from _valley_rows(lev, ks, e, g, H, M, part, hit)


def _valley_rows(lev, ks, e, g, H, M, part, hit):
    """折り返しでない D₂ も含めた D₂(i) の B 払いを、払われる谷で書く行（codex 12/14、consult_d2c.out の 1〜4）。

    p = L_i、τ = F(p+2) − 1 = 段 i−1 の最後の時刻。D₂(i) の下り d は A と B の両方で払われ、B は τ の記録の上りからだけ来る。
    B の払い先は最早の証人 σ（u_σ = p、Σ_{[σ,τ)} (u − p) = −1）から τ までの、p からの最初の下り。
    よって D₂(i) = 1 なら [F(p), τ) を時刻順に四つの相に分けられる:
      W = [F(p), σ)（何でもよい）、G = [σ, d)（p→p+1→p の往復だけ。下りは L_{i−1} からだけ）、
      V = [d, d の谷の最後の下り]（入口 d = L_i からの一本と、谷の内部の L_{j>i}・深部の下り）、S = その後 τ まで（何でもよい）。
    窓の和 = （G ∪ S の往復の数）−（V ∪ S の p より下の面積）= −1。往復一つは +1、谷の面積は Σ (2(j−i)+1)·下り（入口が 1）。
    最早性（先の谷に候補があれば払い先はそちら）は使わない: 実際の σ_min とその払い先はこの形をみたすので、緩和として健全。
    段・区間のセル (s,k)（段 i の k 昇順、続いて段 i−1 の k 昇順 = 時刻順）に、各 rpart(j,s,k) を四つの相へ分配する。
    境界 σ, d, e′（谷の最後の下り）がどのセルにあるかを一点の 0/1 で持ち、累積和で相の並び W ≤ σ ≤ G ≤ d ≤ V ≤ e′ ≤ S を課す。
    端点条件（VALLEY ≥ 2）: 端点 p_ℓ は u = L_{lev[ℓ]}。
      谷: d < p_ℓ ≤ e′ < e なら u_{p_ℓ} < p（lev[ℓ] > i）。谷は一つの段の中（段の境目は p+1 への初到達）。
      G: σ < p_ℓ ≤ d なら u_{p_ℓ} ∈ {p, p+1}（lev[ℓ] ∈ {i−1, i}）。
    """
    inf = float("inf")
    BIG = M            # 浅い高さの rpart と Nd は ≤ M（z の行と zd の行）
    BIGA = M**3        # Ad ≤ M² Nd ≤ M³
    def vb(b, i, c): return ('vb', b, i, c[0], c[1])
    def vp(ph, j, i, c): return ('vp', ph, j, i, c[0], c[1])
    lo_i = max(e + 2, VALLEY_MIN)
    done = []
    for i in range(lo_i, min(g, H) + 1):
        if i not in VALLEY_LEVELS and VALLEY_LEVELS:
            continue
        done.append(i)
        cells = [(i, k) for k in ks] + [(i - 1, k) for k in ks]   # 時刻順
        D2 = ('D2', i)
        def js(s): return [*range(s, H + 1), 'Nd', 'Ad']          # 104 行の除外（s ≠ e で j < s は無い）と同じ
        # 境界の一点: Σ = D₂(i)。セルが実在する（段 s の L_s に p_{k+1} までに来ていて、p_k で L_{s−1} にまだ来ていない）
        for b in ('sig', 'd', 'e'):
            yield [(vb(b, i, c), 1) for c in cells] + [(D2, -1)], 0, 0
            for c in cells:
                s, k = c
                yield [(vb(b, i, c), 1), (hit(s, k + 1), -1)], -inf, 0
                yield [(vb(b, i, c), 1), (hit(s - 1, k), 1)], -inf, 1
        def cum(b, upto):   # Σ_{c′ ≤ cells[upto]} vb(b, c′)（upto = −1 なら空）
            return [(vb(b, i, c), 1) for c in cells[:upto + 1]]
        for n in range(len(cells)):
            yield cum('sig', n) + [(nm, -1) for nm, _ in cum('d', n)], 0, inf
            yield cum('d', n) + [(nm, -1) for nm, _ in cum('e', n)], 0, inf
        for n, c in enumerate(cells):
            s, k = c
            for j in js(s):
                big = BIGA if j == 'Ad' else BIG
                ps = {ph: vp(ph, j, i, c) for ph in 'WGVS'}
                yield [(ps[ph], 1) for ph in 'WGVS'] + [(part(j, s, k), -1)], 0, 0
                # 相の位置
                yield [(ps['W'], 1)] + [(nm, big) for nm, _ in cum('sig', n - 1)], -inf, big
                yield [(ps['G'], 1)] + [(nm, -big) for nm, _ in cum('sig', n)], -inf, 0
                yield [(ps['G'], 1)] + [(nm, big) for nm, _ in cum('d', n - 1)], -inf, big
                yield [(ps['V'], 1)] + [(nm, -big) for nm, _ in cum('d', n)], -inf, 0
                yield [(ps['V'], 1)] + [(nm, big) for nm, _ in cum('e', n - 1)], -inf, big
                yield [(ps['S'], 1)] + [(nm, -big) for nm, _ in cum('e', n)], -inf, 0
                # 相の中身
                if j != i - 1:
                    yield [(ps['G'], 1)], 0, 0        # G は p と p+1 の間の往復だけ
                if j == i - 1:
                    yield [(ps['V'], 1)], 0, 0        # 谷の中は p より下
                if j == i:
                    yield [(ps['V'], 1), (vb('d', i, c), -1)], 0, 0   # 谷の中の p からの下りは入口 d だけ
            # 深部の面積は相ごとにも 2H+3 以上・Nd が 0 なら 0
            for ph in 'WGVS':
                yield [(vp(ph, 'Ad', i, c), 1), (vp(ph, 'Nd', i, c), -(2 * H + 3))], 0, inf
                yield [(vp(ph, 'Ad', i, c), 1), (vp(ph, 'Nd', i, c), -M**3)], -inf, 0
        # 窓の和: Σ_{V∪S} 面積 − Σ_{G∪S} 往復 = D₂(i)（D₂ = 0 なら G, V, S は空で両辺 0）
        terms = []
        for c in cells:
            s, k = c
            for ph in 'VS':
                terms += [(vp(ph, j, i, c), 2 * (j - i) + 1) for j in range(i, H + 1)]
                terms += [(vp(ph, 'Ad', i, c), 1), (vp(ph, 'Nd', i, c), -2 * i)]
            if s == i - 1:
                for ph in 'GS':
                    terms.append((vp(ph, i - 1, i, c), -1))
        yield terms + [(D2, -1)], 0, 0
        if VALLEY_ENT:
            # W の部分はセルの始まりから、S の部分は（e′ のセルでは）谷の最後の下りの後の上り坂から始まる。
            # その始まりの高さが p 以上なら、部分の中の p より下の下り（L_{j>i}・深部）は、部分の中の p からの下りを入口に持つ。
            # セル (s,k) の始まり = max(p_k, F(L_s)) の高さ: hit(s,k) = 0 なら L_s ≥ p、= 1 なら L_{lev[k]}。
            for c in cells:
                s, k = c
                for ph in 'WS':
                    below = [(vp(ph, j, i, c), 1) for j in range(i + 1, H + 1)] + [(vp(ph, 'Nd', i, c), 1)]
                    ent = (vp(ph, i, i, c), -BIG)
                    if lev[k] <= i:
                        yield below + [ent], -inf, 0
                    else:
                        yield below + [ent, (hit(s, k), -BIG)], -inf, 0
                    if ph == 'S':
                        yield below + [ent, (vb('e', i, c), BIG)], -inf, BIG
        if VALLEY_END:
            for a, c1 in enumerate(cells):
                for c2 in cells[a:]:
                    (s1, k1), (s2, k2) = c1, c2
                    mid = [lev[l] for l in range(k1 + 1, k2 + 1)]
                    if s1 != s2 or any(x <= i for x in mid):
                        yield [(vb('d', i, c1), 1), (vb('e', i, c2), 1)], -inf, 1
                    if any(x not in (i - 1, i) for x in mid):
                        yield [(vb('sig', i, c1), 1), (vb('d', i, c2), 1)], -inf, 1
    if VALLEY_X:
        # 段 i のセル c に D₂(i+1) の下り x = d_{i+1}（L_{i+1} から）があるとき、c の中で x より前にある L_i の下りの本数 n を
        # 二つの分配から読む。高さ i+1 の分配では L_i の下りは往復で、x より前は W と G: n = W_{i+1}(L_i) + G_{i+1}(L_i)。
        # 高さ i の分配では x は W_i・V_i・S_i のどれかの L_{i+1} の下り（G_i には p より下の下りが無い）:
        #   W_i なら n ≤ W_i(L_i)、V_i なら n = W_i(L_i) + V_i(L_i)（谷の入口だけが前）、S_i なら W_i(L_i) + V_i(L_i) ≤ n ≤ 同 + S_i(L_i)。
        for i in done:
            if i + 1 not in done:
                continue
            for k in ks:
                c = (i, k)
                n = ('vxn', i, k)
                xd = vb('d', i + 1, c)
                y = {ph: ('vxy', ph, i, k) for ph in 'WVS'}
                yield [(y[ph], 1) for ph in 'WVS'] + [(xd, -1)], 0, 0
                for ph in 'WVS':
                    yield [(y[ph], 1), (vp(ph, i + 1, i, c), -1)], -inf, 0
                big = 2 * M
                nb = [(vp('W', i, i + 1, c), 1), (vp('G', i, i + 1, c), 1)]
                yield [(n, 1)] + [(nm, -1) for nm, _ in nb] + [(xd, -big)], -big, 0
                yield [(n, 1)] + [(nm, -1) for nm, _ in nb] + [(xd, big)], 0, big
                Wi, Vi, Si = (vp(ph, i, i, c) for ph in 'WVS')
                yield [(n, 1), (Wi, -1), (y['W'], big)], -inf, big
                yield [(n, 1), (Wi, -1), (Vi, -1), (y['V'], big)], -inf, big
                yield [(n, 1), (Wi, -1), (Vi, -1), (y['V'], -big)], -big, inf
                yield [(n, 1), (Wi, -1), (Vi, -1), (y['S'], -big)], -big, inf
                yield [(n, 1), (Wi, -1), (Vi, -1), (Si, -1), (y['S'], big)], -inf, big



def solve(reqs, zero=(), H=5, M=200, verbose=False, lastmin=None, implied=(), totmin=None, Hmin=1, count=None, fresh=False, t2=None, outj=None, t2x=False, before=(), brk=None, nodeep=False, lemB=None, areacap5=False, zeroafter=None, pairmin=None, record=None):
    # before: (i, k) の組。要求 i の時刻が要求 k より前の並びだけを試す
    # t2: Type II の高さ L_{t2}（整数か、複数ならタプル）。深い入口が D₂ になりうる、補題 D はそこで使わない
    # outj: この高さの下りは「q = L_{outj+1} の B 窓の外と分かるもの」だけ数える（Lemma TII。整数かタプル）
    # t2x: Type II j（j−1 が outj にあり j ≥ 3）ごとに、f_j = f_{L_{j−2}} を区切りとして並びに混ぜ（f_j より前は L_{j−1} 以下）、
    #   Eq_j = A₋(L_j) − 4 ≥ 0 を目的関数に足し、窓の中の L_{j−1} の下り ≤ Eq_j + 3、Computation 1、(N)、(W)、(W2)、(V)
    # brk: (C) Case A の区切り T₁（高さ L₀ = x+1、L₁ = x が基準時刻 s₂ の高さ）。dict:
    #   capb: T₁ より前の下りは高さ L_h（h ≥ capb）だけ、capa: T₁ より後に許す一番上（これより上は Nh/Ah にまとめる）、
    #   reach: T₁ より後に下りが要る高さ、d2T: T₁ の直後の区間の L₀ の D₂ を許す（T₁ = d₁）、
    #   b1: 時刻 ≤ T₁ の L₁..L₆ の単位の下界（(B₁)）、b1h: その高さ、desc(j): T₁ が最初の証人より前のときの降りの単位数
    #   fresh が要る（区間ごとの D₂）
    # lemB: Type I の D₂ の Lemma B（基準時刻の前が ≤ L₁ で fresh のとき）。dict:
    #   c2: D₂(L₂) が区間 k にあれば L₂ の B 窓は基準時刻より後（x への記録の up）まで伸びるので、
    #       (L₁ の下りの総数) ≥ c2 + Σ_{j>k} (区間 j の L₂ より下の面積)。c2 = A_{W′}(L₂) − N₊_{W′}(L₁)（窓の T より後の部分、d_{L₂} の 1 と N₊ = A − 1 の −1 は打ち消す）
    #   l3: True なら、L₁ の下りが 0 本のとき f_{L₁} = T で、D₂(L₃) が区間 k にあれば (L₂ の下りの総数) ≥ Σ_{j>k} (L₃ より下の面積)
    #   最初の要求より前の L₁, L₂ の下りは m1pre, m2pre（単位として目的関数に入れる。m2pre の一本は D₂ でもよい）
    # fresh: Lemma F′（h−2 に一度来た後の h の下りは B を受けない＝D₂ にならない）を区間ごとに入れる
    # Hmin < 1: T より前に L₁ より上（L₀ = x, L₋₁ = x+1）へ出てよい。恒等式 (E) はそのまま成り立つ（乱択で確認）。
    # count: 単位に数える高さ（既定 1..H）
    T2S = tuple(sorted(t2)) if isinstance(t2, (tuple, list)) else ((t2,) if t2 is not None else ())
    OUTS = tuple(sorted(outj)) if isinstance(outj, (tuple, list)) else ((outj,) if outj is not None else ())
    HS = list(range(Hmin, H+1)); CNT = set(count) if count is not None else set(range(1, H+1))
    best = None; bestord = None
    XJ = [j for j in T2S if t2x and (j - 1) in OUTS and j >= 3]   # t2x を使う Type II
    MA = 10**6   # big-M（m ≤ M = 200、Ad ≤ M² のもとで面積はこれを超えない）
    RJ = [record] if record is not None else []   # ('R', j): L_{j-2} への初到達（どの語にもある。0 から登るので）
    items = list(range(len(reqs))) + [('F', j) for j in XJ] + [('R', j) for j in RJ] + ([('B', 0)] if brk else [])
    def lvl(it): return (it[1] - 2 if it[0] in ('F', 'R') else 0) if isinstance(it, tuple) else reqs[it][0]
    for order in itertools.permutations(items):
        # 区切り f_j の前に来るものは高さ L_{j−2} に届いていない（要求も他の区切りも、L 番号 ≥ j − 1）
        bad = False
        for pos, it in enumerate(order):
            if isinstance(it, tuple) and it[0] in ('F', 'R'):
                if any(lvl(o2) <= it[1] - 2 for o2 in order[:pos]): bad = True; break
        if bad: continue
        if any(order.index(i) > order.index(k) for i, k in before): continue
        if brk and brk.get('pos') is not None and order.index(('B', 0)) != brk['pos']: continue   # 区切り T₁ の前に来る要求の数を固定
        # 最初の要求より前の区切りは p0 以前（pre）
        first_req = next((pos for pos, it in enumerate(order) if not isinstance(it, tuple)), None)
        if first_req is None: continue
        if RJ: first_req = min(first_req, order.index(('R', RJ[0])))   # 初到達の区切りは切り落とさず区間の始点にする（その区間の下りも元の量に入る）
        if first_req is None: continue
        pre = {it[1] for it in order[:first_req] if it[0] == 'F'}
        bpre = brk is not None and ('B', 0) in order[:first_req]
        order = order[first_req:]
        R = [reqs[i] if not isinstance(i, tuple) else i for i in order]
        r = len(R)
        lev = [(q[1] - 2 if q[0] in ('F', 'R') else (0 if q[0] == 'B' else q[0])) for q in R] + [1]          # 区間 k の端: lev[k] → lev[k+1]
        bpos = next((i for i, q in enumerate(R) if q[0] == 'B'), None)
        fpos = {j: next((i for i, q in enumerate(R) if q[0] == 'F' and q[1] == j), None) for j in XJ}
        prelev = [j - 2 for j in pre]
        idx = {}
        def v(name):
            if name not in idx: idx[name] = len(idx)
            return idx[name]
        for k in range(r):
            for h in HS:
                v(('m',h,k)); v(('z',h,k)); v(('dp',h,k))
            v(('Nd',k)); v(('Ad',k)); v(('zd',k))
        for h in HS: v(('D2',h))
        for h in HS: v(('pu',h))
        for oj in OUTS:
            for k in range(r): v(('o',oj,k))
        if fresh:
            for h in HS:
                for k in range(r): v(('D2k',h,k))
        if lemB:
            v('m1pre'); v('m2pre'); v('q2pre')
            if lemB.get('gen'):
                for h in HS:
                    if h >= 3: v(('mpre',h)); v(('qpre',h))
        if brk:
            v('Upre')
            for k in range(r): v(('Nh',k)); v(('Ah',k))
        for j in XJ:
            v(('Eq',j))
            for k in range(r): v(('yw',j,k)); v(('bm',j,k))
        SH = any(len(q) > 2 and q[2] == 'sh' for q in R if q[0] not in ('F', 'B', 'R'))
        recrows = []
        if RJ:
            start = order.index(('R', RJ[0]))
            recrows = list(_record_rows(lev, start, r, RJ[0] - 2, Hmin, H, M))
            for terms, _, _ in recrows:
                for name, _ in terms: v(name)
        if SH: v('shE'); v('shL')   # 共有のずらし: (j, S, 'sh', a, b) の和は −(S + a·E + b·ℓ)、E ≥ SHK·ℓ ≥ 0
        n = len(idx)
        A = []; lo = []; hi = []
        def row(coef, l, u):
            a = np.zeros(n)
            for name, c in coef: a[idx[name]] += c
            A.append(a); lo.append(l); hi.append(u)
        INF = np.inf
        for terms, lower, upper in recrows: row(terms, lower, upper)
        def area(k, j):   # 区間 k の L_j 以下の下りの面積 Σ (2(h−j)+1) m_h
            return [(('m',h,k), 2*(h-j)+1) for h in HS if h >= j] + [(('Ad',k),1),(('Nd',k),-2*j)]
        # (E)
        for i, q in enumerate(R):
            if q[0] in ('F', 'B', 'R'): continue
            j, S = q[0], q[1]; ge = len(q) > 2 and q[2] == 'ge'   # (j, S, 'ge'): 和が −S 以下（S 以上の全部をまとめて扱う緩和）
            le = len(q) > 2 and q[2] == 'le'   # (j, S, 'le'): S 以下の全部（W の深い塊が要求の S を下げる場合）
            coef = []
            for k in range(i, r):
                for h in HS: coef.append((('m',h,k), 2*(h-j)+1))
                coef.append((('Ad',k), 1)); coef.append((('Nd',k), -2*j))
                if brk: coef.append((('Ah',k), -2)); coef.append((('Nh',k), 1 - 2*j))   # Hmin より上の下り（h ≤ Hmin−1）
            rhs = S + (j-1)*(j-2)//2
            if len(q) > 2 and q[2] == 'sh':
                coef.append(('shE', -q[3])); coef.append(('shL', -q[4]))
            row(coef, -INF if le else rhs, INF if ge else rhs)
        if SH: row([('shE', 1), ('shL', -SHK)], 0, INF)
        for k in range(r):
            a, b = lev[k], lev[k+1]
            if nodeep: row([(('Nd',k),1)], 0, 0)   # L_{H+1} 以下に潜らない場合（深い谷の場合分けの片側）
            if zeroafter:   # {h: k0}: 区間 k ≥ k0 では L_h の下りなし（'d' は L_{H+1} 以下）。一番深い入口の証人を区間の前に置く場合分け用
                for h, k0 in zeroafter.items():
                    if k >= k0: row([(('Nd',k) if h == 'd' else ('m',h,k),1)], 0, 0)
            row([(('Ad',k),1),(('Nd',k),-(2*H+3))], 0, INF)   # L_{H+1} 以下からの下り一本は面積に 2h+1 ≥ 2H+3（前は H = 5 の 13 のまま）
            row([(('Ad',k),1),(('Nd',k),-M*M)], -INF, 0)
            row([(('Nd',k),1),(('zd',k),-1)], 0, INF); row([(('Nd',k),1),(('zd',k),-M)], -INF, 0)
            for h in HS:
                row([(('m',h,k),1),(('z',h,k),-1)], 0, INF); row([(('m',h,k),1),(('z',h,k),-M)], -INF, 0)
                if a <= h < b: row([(('z',h,k),1)], 1, 1)
                if h >= max(a, b):
                    nxt = ('z',h+1,k) if h < H else ('zd',k)
                    row([(('z',h,k),1),(nxt,-1)], 0, INF)
                if h + 1 < min(a, b):
                    row([(('z',h,k),1),(('z',h+1,k),-1)], -INF, 0)
                # (D)
                row([(('dp',h,k),1),(('m',h,k),-1)], -INF, 0)
                row([(('dp',h,k),1)], 0, 1)
                if a <= h and h not in T2S:
                    nxt = ('z',h+1,k) if h < H else ('zd',k)
                    row([(('dp',h,k),1),(nxt,-1)], 0, INF)
                if h <= b - 2 and h not in T2S:
                    # L1.2: 区間が L_h に達し、終わりが L_{h+2} 以下なら、最後の L_h の下りは L_{h+2} まで降りる深い入口
                    row([(('dp',h,k),1),(('z',h,k),-1)], 0, INF)
                if not (a <= h or h <= b - 2):
                    row([(('dp',h,k),1)], 0, 0)
        if lastmin:
            for h, mn in lastmin.items(): row([(('m',h,r-1),1)], mn, INF)
        if totmin:
            for h, mn in totmin.items(): row([(('m',h,k),1) for k in range(r)], mn, INF)
        for h in HS:
            coef = [(('D2',h),1)] + [(('m',h,k),-1) for k in range(r)] + [(('dp',h,k),1) for k in range(r)]
            row(coef, -INF, 0)
            if h in zero: row([(('D2',h),1)], 0, 0)
            if fresh:
                row([(('D2',h),1)] + [(('D2k',h,k),-1) for k in range(r)], 0, 0)
                for k in range(r):
                    row([(('D2k',h,k),1),(('m',h,k),-1),(('dp',h,k),1)], -INF, 0)
                    if h - 2 >= Hmin:
                        # 前の区間（または区間の始まり、p0 以前の区切り）で h−2 以上に来ていれば、この区間の h の下りは D₂ でない
                        if any(lev[j] <= h - 2 for j in range(k + 1)) or any(pl <= h - 2 for pl in prelev): row([(('D2k',h,k),1)], 0, 0)
                        for j in range(k):
                            row([(('D2k',h,k),1),(('z',h-2,j),1)], -INF, 1)
                        # 同じ区間で h−2 に来て、区間が h より下で終わるなら、その後に D₂ でない h の下りがある
                        if lev[k+1] > h:
                            row([(('m',h,k),1),(('D2k',h,k),-1),(('z',h-2,k),-1)], 0, INF)
            if h in implied and h not in T2S and (h + 2) not in T2S and h + 2 <= H and (h + 2) in CNT:
                # 補題 D: T より前の L_h の D2（Type I）は L_{h+2} の単位を生む。その下りは最初の証人より前に落ちうるので、
                # 区間の外の単位 pu（恒等式には入らず、目的関数にだけ入る）を許す（2026-12-07 agy の指摘で修正）
                coef = [(('m',h+2,k),1) for k in range(r)] + [(('D2',h+2),-1), (('D2',h),-1), (('pu',h+2),1)]
                row(coef, 0, INF)
        for oj in OUTS:
            up = oj - 1   # L_{oj−1} に一度来た後の L_{oj} の下りは窓の外
            for k in range(r):
                row([(('o',oj,k),1),(('m',oj,k),-1)], -INF, 0)
                if any(lev[j] <= up for j in range(k + 1)) or any(pl <= up for pl in prelev):
                    row([(('o',oj,k),1),(('m',oj,k),-1)], 0, INF)
                else:
                    for j in range(k):
                        if up >= Hmin: row([(('o',oj,k),1),(('m',oj,k),-1),(('z',up,j),-M)], -M, INF)
                    if up >= Hmin and lev[k+1] > oj:
                        row([(('o',oj,k),1),(('z',up,k),-1)], 0, INF)
        for j in XJ:
            oj = j - 1; fb = j - 2; fp = fpos[j]
            if fp is not None:
                for k in range(fp):
                    for h in HS:
                        if h <= fb: row([(('z',h,k),1)], 0, 0)
            # 窓の中の L_{oj} の下り ≤ m_in = A₋ − 1 = Eq + 3
            row([(('Eq',j),1)] + [(('o',oj,k),1) for k in range(r)] + [(('m',oj,k),-1) for k in range(r)], -3, INF)
            if j in HS:
                # (N) Type II の D₂ は次の一歩も下り（谷が L_{j+2} に届く）。その下りも区間の中（谷は T より前に終わる）
                nxt = [(('m',j+1,k),1) for k in range(r)] if j < H else [(('Nd',k),1) for k in range(r)]
                row([(('D2',j),-1)] + nxt, 0, INF)
                if fresh:
                    for k in range(r):
                        if j < H:
                            coef = [(('m',j+1,k),1)] + ([(('m',j+1,k+1),1)] if k + 1 < r and lev[k+1] == j + 1 else [])
                        else:
                            coef = [(('Nd',k),1)]
                        row([(('D2k',j,k),-1)] + coef, 0, INF)
            if j in HS and fp is not None:
                # (W) D₂ が p0 より前なら [p0, f) の面積 ≤ Eq + 3。D₂ が区間 k0 にあれば k0 より後で f より前は ≤ Eq（+3）
                coef = []
                for k in range(fp): coef += area(k, j)
                coef += [(('Eq',j),-1),(('D2',j),-MA)]
                row(coef, -INF, 3)
                if fresh:
                    for k0 in range(fp):
                        coef = []
                        for k in range(k0 + 1, fp): coef += area(k, j)
                        if not coef: continue
                        extra = 3 if (k0 + 1 < r and lev[k0+1] == j + 1) else 0
                        coef += [(('Eq',j),-1),(('D2k',j,k0),MA)]
                        row(coef, -INF, extra + MA)
                # (W2) 区間 k′ に窓の中の L_{oj} の下りがあれば、k′ より後で f より前の区間は窓の中: 面積 ≤ Eq + 4
                for kp in range(fp):
                    row([(('m',oj,kp),1),(('o',oj,kp),-1),(('yw',j,kp),-M)], -INF, 0)
                    coef = []
                    for k in range(kp + 1, fp): coef += area(k, j)
                    if not coef: continue
                    coef += [(('Eq',j),-1),(('yw',j,kp),MA)]
                    row(coef, -INF, 4 + MA)
            if fresh and j <= H:
                # (V) 両端が L_j 以上の区間で、L_j の下りがちょうど一本でそれが D₂ なら、その谷の面積 ≤ Eq + 4
                for k in range(r):
                    if lev[k] <= j and lev[k+1] <= j:
                        row([(('m',j,k),1),(('bm',j,k),-2)], 0, INF)
                        coef = area(k, j) + [(('Eq',j),-1),(('D2k',j,k),MA),(('bm',j,k),-MA)]
                        row(coef, -INF, 4 + MA)
            if fp is not None:
                # Computation 1
                for i in range(fp):
                    if R[i][0] != oj: continue
                    coef = []
                    for k in range(i, fp):
                        for h in HS: coef.append((('m',h,k), 2*(h-oj)+1))
                        coef.append((('Ad',k),1)); coef.append((('Nd',k),-2*oj)); coef.append((('o',oj,k),-MA))
                    coef.append((('Eq',j),-MA))
                    row(coef, -INF, 11)
        if brk:
            bk = bpos if bpos is not None else 0   # 区切りが最初の証人より前なら全区間が T₁ より後
            for k in range(r):
                row([(('Ah',k),1),(('Nh',k),-(1 - Hmin))], 0, INF)
                row([(('Ah',k),1),(('Nh',k),-M*M)], -INF, 0)   # 上の面積は上の下りが無ければ 0（12/8 21時に足した。無いと Ah だけで正の重みをただで作れた）
                if brk.get('top1'):   # 上限より上は一段（L_{Hmin−1}）だけ: 上の下りは全部その高さから（A2: s′ < τ₁ なので x+2 まで）
                    row([(('Ah',k),1),(('Nh',k),-(1 - Hmin))], -INF, 0)
                row([(('Nh',k),1)], 0, M)
                after = bpre or (bpos is not None and k >= bpos)
                if not after:
                    row([(('Nh',k),1)], 0, 0)
                    for h in HS:
                        if h < brk['capb']: row([(('m',h,k),1)], 0, 0)
                else:
                    for h in HS:
                        if h < brk['capa']: row([(('m',h,k),1)], 0, 0)
                        if h in CNT and not brk.get('d2after') and not (brk.get('d2T') and h == 0 and not bpre and k == bpos): row([(('D2k',h,k),1)], 0, 0)   # d2after: 区切りの後も D₂ を許す（A1 の d での区切り）
                    if brk['capa'] > Hmin: row([(('Nh',k),1)], 0, 0)
            if brk.get('after_min'):   # 区切りの後（区間 ≥ bpos、区切りが最初の証人より前なら全区間）に要る下りの本数 {h: 本数}、'Nh' は上限より上の下り
                k0 = 0 if bpre else bpos
                for h, cmin in brk['after_min'].items():
                    row([(('Nh',k) if h == 'Nh' else ('m',h,k),1) for k in range(k0, r)], cmin, INF)
            if not bpre:
                for h in brk.get('reach', ()):
                    row([(('z',h,k),1) for k in range(bpos, r)], 1, INF)
                coef = [('Upre',1)]
                for k in range(bpos):
                    for h in brk['b1h']:
                        coef += [(('m',h,k),1), (('D2k',h,k),-1)]
                row(coef, brk['b1'], INF)
            else:
                row([('Upre',1)], brk['b1'], INF)
        if areacap5:   # 二段目の場合分け「深い谷の L₃ の入口は全部、窓の中の証人を L₄ の下りで払う」: L₅ より下の面積 ≤ m₅ + m₄ + m₃（全区間の和）
            coef = []
            for k in range(r):
                coef += area(k, 5)
                for h in (3, 4, 5):
                    if h in HS: coef.append((('m',h,k),-1))
            row(coef, -INF, 0)
        if lemB:
            m1all = [('m1pre',1)] + [(('m',1,k),1) for k in range(r)]
            m2all = [('m2pre',1)] + [(('m',2,k),1) for k in range(r)]
            row([('q2pre',1)], 0, 1); row([('q2pre',1),('m2pre',-1)], -INF, 0)
            row([('q2pre',1)] + [(('D2k',2,k),1) for k in range(r)], -INF, 1)
            if 1 in zero: row([('m1pre',1)], 0, INF)
            for k in range(r):
                if 2 in HS and lemB.get('c2') is not None:
                    coef = list(m1all)
                    for j in range(k + 1, r): coef += [(nm, -cf) for nm, cf in area(j, 2)]
                    coef.append((('D2k',2,k), -MA))
                    row(coef, lemB['c2'] - MA, INF)
                if lemB.get('l3') and 3 in HS:
                    coef = list(m2all)
                    for j in range(k + 1, r): coef += [(nm, -cf) for nm, cf in area(j, 3)]
                    coef.append((('D2k',3,k), -MA))
                    coef += [(nm, MA * cf) for nm, cf in m1all]
                    row(coef, -MA, INF)
        if lemB and lemB.get('gen') and fresh:
            # 一般の高さの Lemma B（LEMBG）: D₂(L_j) が区間 k にあり、区間 k..k′ に L_{j−2} 以下からの下りが無く、
            # 区間 k..k′−1 の終わりが L_{j−2} に届かないなら、B 窓（f_{L_{j−2}} − 1 まで）は区間 k′ の終わりまで続く。
            # 窓の L_{j−1} の時刻は（L_j より下の面積）− 1 個で、最後の上りを除いて下りが続く:
            # （p₀ より前を含む区間 ≤ k′ の L_{j−1} の下り）≥ Σ_{k+1..k′} area(·, j) − 2
            for h in HS:
                if h >= 3:
                    row([(('qpre',h),1)], 0, 1); row([(('qpre',h),1),(('mpre',h),-1)], -INF, 0)
                    row([(('qpre',h),1)] + [(('D2k',h,k),1) for k in range(r)], -INF, 1)
            def preall(h):
                return [('m1pre',1)] if h == 1 else ([('m2pre',1)] if h == 2 else ([(('mpre',h),1)] if h >= 3 else []))
            # p₀ より前に L_h から下りていれば L_h に来ているので、Lemma F′ により後の L_{h′}（h′ ≥ h + 2）の下りは D₂ でない
            for hp in (HS if not _osl.environ.get('LEMBG_NOPRE') else ()):
                pv = preall(hp)
                if not pv: continue
                for h2 in HS:
                    if h2 < hp + 2: continue
                    for k in range(r): row([(('D2k',h2,k),M)] + pv, -INF, M)
            for j in (HS if not _osl.environ.get('LEMBG_NOROW') else ()):
                if j - 2 < Hmin or j - 1 < 1: continue
                for k in range(r):
                    for kp in range(k, r):
                        if any(lev[kk+1] <= j - 2 for kk in range(k, kp)): break
                        # own=True: 区間 k が L_j 以上で始まり、区間 k の L_j の下りがその D₂ 一本なら、区間 k の L_j より下はその谷だけで窓の中
                        for own in ((False, True) if (lev[k] <= j and not _NOOWN) else (False,)):
                            if not own and kp == k: continue
                            # 左辺は T までの全部の L_{j−1} の下り（窓は f_{L_{j−2}} ≤ T で終わる。区間 k′ までに限ると、
                            # k′ の後の L_{j−1}↔L_j の往復で窓の L_{j−1} の時刻が増える場合を取りこぼして健全でない: 12/9 10:0x）
                            coef = preall(j - 1) + [(('m',j-1,kk),1) for kk in range(r)]
                            for kk in range(k if own else k + 1, kp + 1): coef += [(nm, -cf) for nm, cf in area(kk, j)]
                            coef.append((('D2k',j,k), -MA))
                            if not (own and kp == k):   # D₂ 自身の谷だけを数えるなら、その谷は必ず窓の中（D₂ より前に L_{j−2} に来ていない）
                                for kk in range(k, kp + 1):
                                    coef += [(('m',h,kk), MA) for h in HS if h <= j - 2]
                            # 緩め: MA(1 − D2k) + MA(m_{j,k} − D2k)（own のとき。D2k ≤ m なので D2k = 0 でも緩む）
                            if own: coef += [(('m',j,k), MA), (('D2k',j,k), -MA)]
                            row(coef, -2 - MA, INF)
        if pairmin and fresh:   # (i, k, K): 要求 i の証人が要求 k の証人より前なら、その間の区間の単位（数える高さの下り − D₂）≥ K（潜りの補題の仮置き）
            i3, i2, Kmin = pairmin
            if i3 in order and i2 in order and order.index(i3) < order.index(i2):
                ks = range(order.index(i3), order.index(i2))
                row([(('m',h,k),1) for k in ks for h in HS if h in CNT] + [(('D2k',h,k),-1) for k in ks for h in HS if h in CNT], Kmin, INF)
        if _osl.environ.get('LADDER_FIX'):   # デバッグ用: "名前=値;…"（名前は Python の式、例 ('m',5,0)=1）
            for it in _osl.environ['LADDER_FIX'].split(';'):
                nm, val = it.rsplit('=', 1); nm = eval(nm)
                if nm in idx: row([(nm, 1)], float(val), float(val))
        c = np.zeros(n)
        if lemB:
            c[idx['m1pre']] += 1; c[idx['m2pre']] += 1; c[idx['q2pre']] -= 1
            if lemB.get('gen'):
                for h in HS:
                    if h >= 3 and h in CNT: c[idx[('mpre',h)]] += 1; c[idx[('qpre',h)]] -= 1
        if brk: c[idx['Upre']] += 1
        for k in range(r):
            for h in HS:
                if h in CNT: c[idx[('m',h,k)]] += 1
            for oj in OUTS: c[idx[('o',oj,k)]] += 1
        for h in HS:
            if h in CNT: c[idx[('D2',h)]] -= 1
            c[idx[('pu',h)]] += 1   # 区間の外の補題 D の単位（使うのは CNT の高さだけ）
        for j in XJ: c[idx[('Eq',j)]] += 1
        lb = np.zeros(n); ub = np.full(n, np.inf)
        for name, i in idx.items():
            if name[0] in ('z','dp','zd','D2','D2k','bm','yw','rhit','rfold','rA','rB','rU','rBD','vb','vxy'): ub[i] = 1
            if name[0] == 'rU' and name[1] in CNT: c[i] += 3
        if OBJ_UB is not None:
            A.append(c.copy()); lo.append(-np.inf); hi.append(float(OBJ_UB))
        if _SOLVER == 'cpsat':
            res = _cpsat(c, A, lo, hi, lb, ub)
        else:
            res = milp(c, constraints=LinearConstraint(np.array(A), lo, hi), integrality=np.ones(n), bounds=Bounds(lb, ub), options=(eval(_osl.environ['LADDER_OPT']) if _osl.environ.get('LADDER_OPT') else None))
        if res.status == 2:   # 実行不能 = この並びは起きない
            continue
        if res.status == 0:
            base = round(res.fun)
        else:   # 反復の上限などで打ち切り: 最適値は分からないので、分枝限定の下界（無ければ −∞）を使う。飛ばすと下界が高く出て健全でない
            db = getattr(res, 'mip_dual_bound', None)
            base = int(np.ceil(db - 1e-6)) if db is not None and np.isfinite(db) else -10**6
            STOPS.append((res.status, base))
            import sys as _sys
            print(f'ladder_ilp: MILP 打ち切り（status {res.status}）、下界 {base} を使う', file=_sys.stderr)
        val = base + (brk['desc'](lev[0]) if brk and bpre else 0)
        if best is None or val < best:
            best = val; bestord = R
            global LAST
            LAST = (dict(idx), res.x)   # 調べる用: 最小を与えた並びの変数の名前と値
            if verbose:
                x = res.x
                print('  record:', {k: int(round(x[i])) for k, i in idx.items() if isinstance(k, tuple) and k[0] in ('rfold','rA','rB','rhit') and round(x[i])}, ' part:', {k: int(round(x[i])) for k, i in idx.items() if isinstance(k, tuple) and k[0]=='rpart' and round(x[i])})
                print('  並び', R, '最小', val, ' m:', [[int(round(x[idx[('m',h,k)]])) for h in HS] + [int(round(x[idx[('Nd',k)]]))] for k in range(r)],
                      ' D₂:', {h: int(round(x[idx[('D2',h)]])) for h in HS if round(x[idx[('D2',h)]])},
                      ' pre:', {nm: int(round(x[idx[nm]])) for nm in ('m1pre','m2pre','Upre') if nm in idx and round(x[idx[nm]])},
                      ' 深い(Nd,Ad):', [(int(round(x[idx[('Nd',k)]])), int(round(x[idx[('Ad',k)]]))) for k in range(r)],
                      ' 上(Nh,Ah):', [(int(round(x[idx[('Nh',k)]])), int(round(x[idx[('Ah',k)]]))) for k in range(r)] if brk else '')
    return best, bestord

if __name__ == '__main__':
    reqs = [tuple(int(t) for t in s.split(':')) for s in sys.argv[1].split()]
    zero = ()
    if '--zero' in sys.argv: zero = tuple(int(t) for t in sys.argv[sys.argv.index('--zero')+1].split(','))
    lastmin = None
    if '--last' in sys.argv: lastmin = {int(a): int(b) for a, b in (t.split(':') for t in sys.argv[sys.argv.index('--last')+1].split(','))}
    implied = ()
    if '--implied' in sys.argv: implied = tuple(int(t) for t in sys.argv[sys.argv.index('--implied')+1].split(','))
    best, order = solve(reqs, zero, verbose='-v' in sys.argv, lastmin=lastmin, implied=implied)
    print('要求', reqs, 'D2=0 の高さ', zero, '→ T より前の単位の最小', best, '（並び', order, '）')
