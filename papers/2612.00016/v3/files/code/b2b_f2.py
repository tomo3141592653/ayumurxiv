"""b2b_f2.py: (B₂) Frame 2（x−1 ∈ T₂、d_{x−1} < d_x、ほかの Type II なし）Case B、Branch B2（s_y < f_{x+1}）。
設計は b2b_f2b2_design.md。以下は b2b.py の説明（共通の部品）。
(B₂) Case B（s_y < d_x）で A_post ≤ 3 の場合を機械で確かめる（Type II なし）。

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
import sys, os, functools, itertools
from ladder_ilp import solve

K = int(sys.argv[1]) if len(sys.argv) > 1 else 8
MIND = int(os.environ.get('MIND', '0'))
MAXD = int(sys.argv[2]) if len(sys.argv) > 2 else 5

MAXREQ = int(os.environ.get("MAXREQ", "3"))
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


@functools.lru_cache(None)
def bef_f2(reqs, dm1pre, tii):
    # s_y より前（L′_k = x + 1 − k、T = s_y は L′_1）。d_{x−1} が s_y より前なら L′_2 は Type II の高さ
    if not reqs:
        return 0
    z = (0, 1) if dm1pre else (0, 1, 2)
    kw = dict(t2=2) if dm1pre else {}
    if tii:
        kw['outj'] = 1   # x の下りは B_{x−1} の外のもの（o）だけ。s_y より前は x+1 に来ていないので o は 0 でありうる
        cnt = [0, 2, 3, 4, 5, 6]
    else:
        cnt = list(range(0, 7))
    r = solve(list(reqs), zero=z, H=6, Hmin=0, count=cnt, fresh=True, **kw)
    return r[0] if r[0] is not None else 99

def opts_f2(w, dm1):
    """下りごとの (高さ, 位置, 選択肢)。選択肢 = (単位, 要求 or None, D₀ か)。dm1 = W の中の d_{x−1} の位置（None なら s_y より前）"""
    L = len(w); res = []
    full = list(w) + [0]
    for i in range(L):
        if full[i+1] >= full[i]: continue
        r = full[i]
        if r < -5: continue
        if r == 1:
            res.append((r, i, [(1, None, False)])); continue
        j = next((q for q in range(i+1, L+1) if full[q] == r), None)
        if j is None:
            res.append((r, i, [(1, None, False)])); continue
        base = r - 2; up = j - 1
        inner = any(full[t] == base and sum(full[q] - base for q in range(t, up)) == -1 for t in range(0, up))
        k = 1 - base; S = 1 + sum(full[q] - base for q in range(0, up))
        req = (k, S) if k <= 6 else None
        if i == dm1:   # d_{x−1}: D₂、単位 0。自分の戻りで A（証人は x−3）
            res.append((r, i, [(0, None if inner else req, False)])); continue
        if inner:
            res.append((r, i, [(1, None, False)])); continue
        # B は無い: x の B は d_x、x−1 の B は d_{x−1}、x−2 以下は f_x ≤ s_y の後で Lemma F′
        res.append((r, i, [(4, None, True), (1, req, False)]))
    return res

bad = 0; n = 0
WONLY = os.environ.get('WONLY')
SHN = int(os.environ.get('SHARDN', '0')); SHK = int(os.environ.get('SHARDK', '0'))
for wi, w in enumerate(words()):
    if SHN and wi % SHN != SHK: continue   # 分けて並べて回す
    if WONLY and tuple(int(t) for t in WONLY.split()) != w: continue
    if sum(1 for a, b in zip(w, w[1:] + (0,)) if b < a) < MIND: continue   # MIND 本より少ない下りの W は別の実行で済み
    n += 1
    sumx = sum(w)
    fx1 = next((i for i in range(len(w)) if w[i] == 1), None)   # W の中の f_{x+1}（無ければ B2b: d_x < f_{x+1}）
    B2a = fx1 is not None
    tail = 0; inside = False
    for i in range(len(w) - 1, -1, -1):
        tail += w[i] + 2
        if w[i] == -2 and tail == -3:
            inside = True
    sreq = None if inside else (3, 3 + sum(h + 2 for h in w))
    # d_{x−1} の位置: s_y より前、または W の中の Type II の入口（−1 → −2 → −3）で f_{x+1} より前
    dm1s = [None] + [i for i in range(len(w) - 2) if w[i] == -1 and w[i+1] == -2 and w[i+2] == -3 and (fx1 is None or i < fx1)]
    xt = [i for i in range(len(w)) if w[i] == 0]
    worst = None
    for dm1 in dm1s:
        dopts = opts_f2(w, dm1)
        # Lemma TII の (A₋(x−1) − 4): x−1 の B 窓は d_{x−1}（なければ s_y）から τ_{x−1} = f_{x+1} − 1 までを含む（σ ≤ d_{x−1}）。
        # その区間の W の部分の x−1 より下の面積を A₋ の下界にする（B2b は d_x まで、post は数えない）。2026-12-07 23:5x
        st = dm1 if dm1 is not None else 0
        en = fx1 if B2a else len(w)
        AW = sum(-1 - h for h in w[st:en] if h < -1)
        AWX = max(0, AW - 4)
        for ap in range(0, 4):
            P = ap - sumx
            if P < 3: continue
            for a1 in range(0, ap + 1):
                a2 = ap - a1
                for b1 in range(0, P - 2):
                    if w[-1] == -1 and b1 != a1: continue   # 補題 P: u(d_x − 1) = x − 1 なら σ_x = d_x、b₁ = a₁
                    extra = P - 3 - b1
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
                    Aks = [sum(-h for h in w if h < 0) + a1 + 1]
                    if cand:
                        t = min(cand)
                        Akt = sum(-h for h in w[t:] if h < 0) + a1 + 1
                        if sum(1 for h in w[t:] if h == 1) + b1 == Akt - 1:
                            Aks.append(Akt)
                    Ak = min(Aks)
                    combos = itertools.product(*[o for _, _, o in dopts])
                    if MIND:
                        # 払われない（単位 4）の選択は下界を上げるだけなので、一番安い選び方で ILP なしの下界が K に届けば全部届く
                        mc = tuple(min(o, key=lambda c: c[0]) for _, _, o in dopts)
                        lo = sum(c[0] for (r, _, _), c in zip(dopts, mc) if r <= -1)
                        wx = sum(c[0] for (r, _, _), c in zip(dopts, mc) if r == 1)
                        xm = [(i, c) for (r, i, _), c in zip(dopts, mc) if r == 0]
                        tm = sum((1 if (B2a and i > fx1) else 0) + (3 if c[2] else 0) for i, c in xm) + (1 if B2a else 0) + (ap if B2a else 0) + AWX
                        am = sum(c[0] for i, c in xm) + ap
                        cm = max(tm, am - 2, 0)
                        xx = max(wx + b1 + b2, Ak - 1)
                        if max(3, lo) + cm + xx >= K: continue
                    for combo in combos:
                        low = sum(c[0] for (r, _, _), c in zip(dopts, combo) if r <= -1)
                        wx1 = sum(c[0] for (r, _, _), c in zip(dopts, combo) if r == 1)
                        xs = [(i, c) for (r, i, _), c in zip(dopts, combo) if r == 0]
                        reqs = [c[1] for c in combo if c[1] is not None]
                        if sreq: reqs = [sreq] + reqs
                        reqs = tuple(sorted(set(reqs), key=lambda q: -abs(q[1]))[:MAXREQ])
                        x1 = max(wx1 + b1 + b2, Ak - 1)
                        x1u = wx1 + b1 + b2
                        # c′(x) の数え（ILP を除く部分）
                        tii = sum((1 if (B2a and i > fx1) else 0) + (3 if c[2] else 0) for i, c in xs)
                        tii += (1 if B2a else 0) + (ap if B2a else 0)    # d_x ∈ m_out、post の x の下り（f_{x+1} の後）
                        tii += AWX
                        allc = sum(c[0] for i, c in xs) + ap            # 全部版（− 2 は後で）
                        cx = max(tii, allc - 2, 0)
                        b_i1 = 3 + cx + x1      # (S) の Frame 2 の読み: 時刻 ≤ d_x の [x−5, x−1] で 3（W の x−1 以下の下りを含む）
                        b_lb = low + cx + x1
                        if max(b_i1, b_lb) >= K:
                            b_ilp = -1   # ILP を呼ぶまでもなく K に届く（2026-12-07 23:5x、下り 7〜10 本の実行のため）
                        else:
                            b_ilp = max(bef_f2(reqs, dm1 is None, True) + low + tii + x1u,
                                        bef_f2(reqs, dm1 is None, False) - 2 + low + allc + x1u)
                        tot = max(b_ilp, b_i1, b_lb)
                        if worst is None or tot < worst[0]:
                            worst = (tot, dm1, ap, a1, b1, combo, b_ilp, b_i1, b_lb)
    if worst is not None and worst[0] < K:
        bad += 1
        print('届かない', ' '.join(map(str, w)), '合計', worst[0], 'd_{x−1}', worst[1], 'A_post,a1,b1', worst[2:5], '払い', worst[5], '下界 ILP/I1/LemB', worst[6:], flush=True)
print('W の数', n, '届かない', bad)
