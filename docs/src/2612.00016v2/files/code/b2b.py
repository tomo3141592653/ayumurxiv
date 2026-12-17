"""(B₂) Case B（s_y < d_x）で A_post ≤ 3 の場合を機械で確かめる（Type II なし）。

設定: x, y = x+2 ∈ T₁、x±1 ∉ T₁。W = [s_y, d_x)（高さ x から始まり、d_x−1 は x±1）。d_x より前は ≤ x+1。
post = [d_x+2, d_y]: A_post ≤ 3 なので x からの一歩の谷 A_post 個（τ_x より前に a1 個）と、x+1 の下り b1（τ_x より前、x ↔ x+1 の往復）、
f_{x+2} から d_y までの寄り道 extra（0 か ≥ 3）。P_post = 3 + b1 + extra、Σ_W (u − x) = A_post − P_post（W_y の和 −1 から）。
τ_x より後の谷（A_post − a1 > 0）は x+1 からの下り b2 ≥ 1 を要し extra ≥ 3。
時刻 ≥ s_y の [x−5, x+1] の下りは d_x 以外全部単位（Lemma F′、D₂(x±1) = 0、x の D₂ は d_x）。
W の下りの払われ方: 戻りの上りの証人（高さ r−2）が W の中にあれば A（1）。無ければ 無払い（4）か、s_y より前の証人（要求）、
 B は x−1（x+1 への記録の up）と x+1 だけ（x は d_x、x−2 以下は Lemma F′）。
下界（どれも成り立つ）:
 ILP: s_y より前の梯子 ILP（s_x と証人の要求、高さ x+1..x−5、T = s_y）＋ W の単位 ＋ post の単位
 I1 : 4（[x−5, x−1]、時刻 ≤ d_x）＋ W の x, x+1 の単位 ＋ post の単位（c(x+1) は Lemma B の下界と大きい方）
 LemB: x の B 窓 [σ_x, τ_x) の面積 A_known から c(x+1) ≥ A_known − 1
python3 b2b.py K MAXD
"""
import sys, functools, itertools
from ladder_ilp import solve

K = int(sys.argv[1]) if len(sys.argv) > 1 else 8
MAXD = int(sys.argv[2]) if len(sys.argv) > 2 else 5
MAXREQ = 3
import os
T2J = int(os.environ['T2J']) if os.environ.get('T2J') else None   # Type II q = x − T2J（2..6、単独）。t2x は使わず t2/outj だけ（弱いが健全）
I1V = int(os.environ.get('I1V', '4'))
T2X = os.environ.get('T2X') == '1'
F2B1 = os.environ.get('F2B1') == '1'   # Frame 2（x−1 ∈ T₂, d_{x−1} < d_x）、Branch B1（s_y ≥ f_{x+1}）: B_{x−1} は s_y より前。
#   t2 = L′_2, outj = L′_1 (x), zero = (0, 1)。時刻 ≥ s_y の下りは全部 +1（x−1 の下りは Lemma F′ で B を受けない）、d_x ∈ m_out(x) で +1   # ILP に t2x（Eq = A₋(q) − 4 と窓の中の q+1 の下り ≤ Eq + 3）を入れる
# I1V: I1′ の値（Case B では branch Z は起きないので 4）
X1T2 = os.environ.get('X1T2') == '1'   # x+1 ∈ T₂（Frame 3）: x+1 の D₂ が 1 本ありうる。単位を 1 引き、ILP では x+1 を Type II の高さとして扱う

@functools.lru_cache(None)
def before_shift(reqs):
    # T′ = σ（高さ x−1）。要求 (k′, S′)、L″_k = x − k
    if not reqs:
        return 0
    kw = dict(t2=T2J, outj=T2J - 1, t2x=T2X) if T2J else {}
    z = (-1, 0, 1)
    if X1T2:
        z = (0, 1); kw['t2'] = tuple(sorted(set(((T2J,) if T2J else ()) + (-1,))))
    cnt = [h for h in range(-1, 6) if not (T2J and h == T2J - 1)]   # outj の高さは窓の外の下り o だけで数える（Lemma TII、−2 の分）
    r = solve(list(reqs), zero=z, H=5, Hmin=-1, count=cnt, fresh=True, **kw)
    return r[0] if r[0] is not None else 99

@functools.lru_cache(None)
def before(reqs):
    if not reqs:
        return 0
    kw = dict(t2=T2J + 1, outj=T2J, t2x=T2X) if T2J else {}
    z = (0, 1, 2)
    if F2B1:
        kw = dict(t2=2, outj=1, t2x=T2X); z = (0, 1)
        r = solve(list(reqs), zero=z, H=6, Hmin=0, count=[0, 2, 3, 4, 5, 6], fresh=True, **kw)
        return r[0] if r[0] is not None else 99
    if X1T2:
        z = (1, 2); kw['t2'] = tuple(sorted(set(((T2J + 1,) if T2J else ()) + (0,))))
    cnt = [h for h in range(0, 7) if not (T2J and h == T2J)]   # 同上（2026-12-07 19:5x まで数えていた: 過大）
    r = solve(list(reqs), zero=z, H=6, Hmin=0, count=cnt, fresh=True, **kw)
    return r[0] if r[0] is not None else 99

@functools.lru_cache(None)
def before_all(reqs):
    # q+1 の下りを全部単位に数える（Type II の高さは t2 のまま）。呼ぶ側で −2 する
    if not reqs:
        return 0
    z = (0, 1, 2)
    if F2B1:
        r = solve(list(reqs), zero=(0, 1), H=6, Hmin=0, count=range(0, 7), fresh=True, t2=2)
        return r[0] if r[0] is not None else 99
    r = solve(list(reqs), zero=z, H=6, Hmin=0, count=range(0, 7), fresh=True, t2=T2J + 1)
    return r[0] if r[0] is not None else 99

def words():
    out = []
    def rec(seq, downs):
        h = seq[-1]
        if len(seq) >= 2 and abs(h) == 1:
            out.append(tuple(seq))
        for dh in (1, -1):
            nh = h + dh
            if nh > 1: continue
            nd = downs + (dh < 0)
            if nd > MAXD: continue
            rec(seq + [nh], nd)
    rec([0], 0)
    return out

AP0 = False
def down_options(w):
    """W の下りごとの (高さ, 選択肢のリスト)。選択肢 = (単位, 要求 or None)"""
    L = len(w); res = []
    full = list(w) + [0]   # d_x を末尾に
    for i in range(L):
        nxt = full[i+1]
        if nxt >= full[i]: continue
        r = full[i]
        if r < -5: continue
        if r == 1:
            opts = [(1, None)]   # x+1 の下りの戻りは d_x 以後のこともある: 単位 1
            if X1T2:
                # x+1 の D₂（単位 0）。A は自分の戻りで、証人は高さ x−1。A_post = 0 なら d_x 後は x, x−1, x, x+1 と決まる
                f2 = list(w) + ([0, -1, 0] if AP0 else [0])
                j = next((q for q in range(i+1, len(f2)) if f2[q] == 1), None)
                if j is None and AP0: j = len(f2)   # d_x+3 で x+1 へ
                if j is None:
                    opts.append((0, None))
                else:
                    up = j - 1; base = -1
                    inner = any(f2[t] == base and sum(f2[q] - base for q in range(t, up)) == -1 for t in range(0, up))
                    opts.append((0, ('D2X',) if inner else (2, 1 + sum(f2[q] - base for q in range(0, up)))))
            res.append((r, opts)); continue
        # 戻り: i より後で最初に高さ r に戻る時刻 j（W か d_x）
        j = next((q for q in range(i+1, L+1) if full[q] == r), None)
        if j is None:
            res.append((r, [(1, None)])); continue
        base = r - 2; up = j - 1   # 上りは up → j、窓は Σ_{[t, up)} (u − base) = −1
        inner = any(full[t] == base and sum(full[q] - base for q in range(t, up)) == -1 for t in range(0, up))
        if inner:
            res.append((r, [(1, None)])); continue
        opts = [(4, None)]
        k = 1 - base   # L′ 番号（L′_k = x + 1 − k）
        S = 1 + sum(full[q] - base for q in range(0, up))
        opts.append((1, (k, S) if k <= 6 else None))
        if r == 1:
            opts.append((1, None))   # B
        if r == -1 and not F2B1 and max(full[:i+1]) < 1:
            opts.append((1, ('B', i, j)))   # B（x−1 の窓、Lemma B で後で調べる）。W で先に x+1 に来ていれば Lemma F′ で B なし
        res.append((r, opts))
    return res

R_EXTRA = lambda e: e == 0 or e >= 3
bad = 0; n = 0
WONLY = os.environ.get('WONLY')   # "0 1 0 -1 -2 -1" のように一つの W だけ調べる
for w in words():
    if WONLY and tuple(int(t) for t in WONLY.split()) != w: continue
    n += 1
    sumx = sum(w)
    # s_x
    tail = 0; inside = False
    for i in range(len(w) - 1, -1, -1):
        tail += w[i] + 2
        if w[i] == -2 and tail == -3:
            inside = True
    sreq = None if inside else (3, 3 + sum(h + 2 for h in w))
    AP0 = False; dopts_g = down_options(w)
    AP0 = True; dopts_0 = down_options(w)
    xt = [i for i in range(len(w)) if w[i] == 0]
    worst = None
    for ap in range(0, 4):
        dopts = dopts_0 if (X1T2 and ap == 0) else dopts_g
        P = ap - sumx
        if P < 3: continue
        for a1 in range(0, ap + 1):
            a2 = ap - a1
            for b1 in range(0, P - 2):
                extra = P - 3 - b1          # = b1′ + 3 b2 + 5 b3（f_{x+2} 以後、b1′ ≥ 1 なら b2 ≥ 1、a2 ≥ 1 なら b1′ ≥ 1）
                b1p = None
                for c1 in range(0, extra + 1):
                    if a2 >= 1 and c1 == 0: continue
                    rest = extra - c1
                    ok = any(rest - 3*q2 >= 0 and (rest - 3*q2) % 5 == 0 for q2 in range(1 if c1 >= 1 else 0, rest // 3 + 1))
                    if ok: b1p = c1; break
                if b1p is None: continue
                b2 = b1p
                need = a1 - b1
                cand = [i for i in xt if sum(w[i:]) == need]
                if need == 0: cand.append(len(w))
                Aks = [sum(-h for h in w if h < 0) + a1 + 1]   # σ_x が s_y より前（W 全体が窓に入る）
                if cand:
                    t = min(cand)
                    Akt = sum(-h for h in w[t:] if h < 0) + a1 + 1
                    if sum(1 for h in w[t:] if h == 1) + b1 == Akt - 1:   # Lemma B の等号（σ_x = t のとき）
                        Aks.append(Akt)
                Ak = min(Aks)
                post_u = ap + b1 + b2
                for combo in itertools.product(*[o for _, o in dopts]):
                    wu = sum(c[0] for c in combo)
                    wx = sum(c[0] for (r, _), c in zip(dopts, combo) if r == 0)
                    wx1 = sum(c[0] for (r, _), c in zip(dopts, combo) if r == 1)
                    wd2 = sum(1 for (r, _), c in zip(dopts, combo) if r == 1 and c[0] == 0)
                    if wd2 > 1: continue   # D₂ は高さごとに 1 本
                    breq = [c[1] for c in combo if isinstance(c[1], tuple) and c[1][0] == 'B']
                    if len(breq) > 1: continue   # B の払いは高さごとに 1 本（W の B は x−1 だけ）
                    reqs = [c[1] for c in combo if c[1] is not None and c[1][0] not in ('B', 'D2X')]
                    if sreq: reqs = [sreq] + reqs
                    reqs = tuple(sorted(set(reqs), key=lambda q: -abs(q[1]))[:MAXREQ])
                    if X1T2:
                        dpost = 0 if wd2 else (1 if (b1 + b2) > 0 else 0)   # D₂ が W に無ければ post にあるかもしれない
                        x1 = max(wx1 + b1 + b2 - dpost, Ak - 2)            # B 窓の x+1 の下りの一本が D₂ かもしれない
                    else:
                        dpost = 0
                        x1 = max(wx1 + b1 + b2, Ak - 1)
                    qx = 0; shifted = False; infeasible = False
                    for (_, i, j) in breq:
                        A1 = sum(-1 - h for h in w[i+1:j] if h < -1)   # e の谷の x−1 より下の面積
                        prev = [p for p in range(i) if w[p] == -1 and w[p+1] == -2]
                        if prev:
                            avail = sum(1 for h in w[prev[-1]+1:] if h == 0) + 1 + a1
                            if avail < A1 - 1: infeasible = True
                        else:
                            avail = sum(1 for h in w if h == 0) + 1 + a1
                            qx = max(qx, A1 - 1 - avail)
                    if infeasible: continue
                    if qx > 0:
                        # [σ, s_y) は x−1, x, …, x−1（x の時刻 qx 個）。要求を T′ = σ へずらす
                        vals = []
                        for qq in (qx, qx + 1):
                            r2 = tuple((1 - k, S + (2*qq + 1) * (k - 1) - (qq + 1)) for (k, S) in reqs if 1 - k >= -5 + 0 and (1 - k) >= 0) if False else None
                            rs = []
                            for (k, S) in reqs:
                                rb = 1 - k           # 証人の高さ（x からの差）
                                if -rb > 5: continue
                                rs.append((-rb, S + (2*qq + 1) * (-rb) - (qq + 1)))
                            vals.append(before_shift(tuple(rs)) + qq)
                        bef = min(vals)
                    else:
                        bef = before(reqs)
                    b_ilp = bef + wu + post_u - dpost
                    b_i1 = I1V + wx + (ap) + x1 + qx
                    b_lb = (wu - wx1) + ap + x1 + qx
                    if T2J == 2:   # q+1 = x−1、D₂(x−1) = 0 なので Lemma TII の (1 − D₂) = 1 が下りと別に入る
                        b_ilp += 1; b_lb += 1
                    if T2J and qx == 0 and not X1T2:
                        b_ilp = max(b_ilp, before_all(reqs) + wu + post_u - 2)
                    if F2B1:
                        alt = before_all(reqs) + wu + post_u - 2   # c′(x) ≥ m(x) − 2 − D₂(x)、d_x を m に入れて −1 で相殺
                        b_ilp += 1; b_lb += 1                       # d_x ∈ m_out(x)
                        b_ilp = max(b_ilp, alt)
                    tot = max(b_ilp, b_i1, b_lb)
                    if worst is None or tot < worst[0]:
                        worst = (tot, ap, a1, b1, combo, b_ilp, b_i1, b_lb)
    if worst is not None and worst[0] < K:
        bad += 1
        print('届かない', ' '.join(map(str, w)), '合計', worst[0], 'A_post,a1,b1', worst[1:4], '払い', worst[4], '下界 ILP/I1/LemB', worst[5:], flush=True)
print('W の数', n, '届かない', bad)
