"""ladder_ilp_rec_valley の谷の行に、行を足す版（元のファイルは触らない。読み込むと LV._valley_rows を差し替える）。

足す行（どれも環境変数で入切。既定は全部切）:
  VALLEY_XREV=1  VALLEY_X の逆向き: 段 i のセルで d_{i+1} より後の L_i の下りの本数 n′ を、高さ i+1 の分配（S_{i+1}(L_i)）と
                 高さ i の分配（d_{i+1} が W_i なら n′ ≥ G_i+V_i+S_i、V_i なら n′ = S_i、S_i なら n′ ≤ S_i）で一致させる。
                 n′ = rpart − n なので VALLEY_X と同値のはず（測って確かめる）。VALLEY_X=1 が要る。
  VALLEY_XGEN=1  隣の高さ i, i+1 の共通の段 i のセルで、片方の高さの境目の時刻（σ, d, e′）が、もう片方の高さの分配のどの相
                 （W=[F,σ)、G=[σ,d)、V=[d,e′]、S=(e′,τ)）にあるかを二値で選び、全部の高さ j（L_j と深部の本数）について
                 「境目より前の本数」を二つの分配から読んで不等式でつなぐ（VALLEY_X は d_{i+1} と j=i だけだった）。
                 さらに同じ高さの境目どうしの相の順（σ ≤ d ≤ e′）と、d_{i+1} の谷が高さ i の一つの相に収まること（e′_{i+1} の相 = d_{i+1} の相）。
  VALLEY_AWIT=1  D₂(i) の下り d の A の払い（谷の戻りの上り t、L_{i+2} の時刻 x から Σ_{[x,t)} (u − L_{i+2}) = −1）の証人の行。
                 x のセル（段 i+2..i−1）を二値で選び、各セルの下りのうち [x,t) に入る本数 aw を置いて、
                 Σ (2(j−i−2)+1)·aw = D₂(i)（窓の和が −1 ⇔ 下りの重みの和が 1。x の高さ L_{i+2} と t の高さ L_{i+1} の差の項は 0）。
                 x のセルより後は全部（段 i, i−1 では t より前 = W+G+V）、前は 0。x のセルの中は入口の鎖（x の高さ L_{i+2} から下る
                 下りには途中の高さの下りが要る）と、セルの始まりから x までの部分の鎖。i+2 ≤ min(g, H) の高さだけ（x ≥ R が言える範囲）。
  VALLEY_DEEP=1  深部（L_{H+1} より下）の面積の整数性: 深い下り一本の面積 2j+1 は奇数なので、どの部分でも Ad − Nd は偶数
                 （rpart・相の部分・A の窓の部分に par 変数）。始まりが L_H 以上のセル（max(s, lev[k]) ≤ H）では深い下り n 本の面積は
                 高々 L_{H+1}, L_{H+2}, … の一本の鎖の n(n + 2H + 2) なので Ad ≤ (2H+3)·Nd + n(n−1)。n ≤ 4 を二値 dq2..dq5 で厳密に書く。
  VALLEY_CHAIN=1 セルごとの入口の鎖: セル (s,k) の始まりの高さ L_a（a ≤ max(s, lev[k])）より下の L_{j+1} に下りがあれば L_j にもある。
健全性は valley_direct_check2.py（実際の語の値で行を一つずつ評価）で確かめる。"""
import os as _os
import ladder_ilp_rec_valley as LV

X_REV = _os.environ.get('VALLEY_XREV', '0') == '1'
X_GEN = _os.environ.get('VALLEY_XGEN', '0') == '1'
A_WIT = _os.environ.get('VALLEY_AWIT', '0') == '1'
CHAIN = _os.environ.get('VALLEY_CHAIN', '0') == '1'
DEEP = _os.environ.get('VALLEY_DEEP', '0') == '1'
BREAK = _os.environ.get('VALLEY_BREAK', '')   # 検査が効くかを見るためにわざと壊す行（'a' = A の鎖を i+1 から、'x' = V の相の等式を全部の j に、's' = S の相の下りは境目より前に無い）

_orig_valley_rows = LV._valley_rows
inf = float('inf')
RANK = {'W': 0, 'G': 1, 'V': 2, 'S': 3}


def vb(b, i, c): return ('vb', b, i, c[0], c[1])
def vp(ph, j, i, c): return ('vp', ph, j, i, c[0], c[1])


def _done(e, g, H):
    lo_i = max(e + 2, LV.VALLEY_MIN)
    return [i for i in range(lo_i, min(g, H) + 1) if not LV.VALLEY_LEVELS or i in LV.VALLEY_LEVELS]


def _js(s, H, deep=True):
    return [*range(s, H + 1)] + (['Nd', 'Ad'] if deep else ['Nd'])


def _extra_rows(lev, ks, e, g, H, M, part, hit):
    done = _done(e, g, H)
    BIG = M
    BIGA = M ** 3
    if CHAIN:
        for s in range(e, g + 1):
            for k in ks:
                a = max(s, lev[k])
                for j in range(a, H + 1):
                    below = j + 1 if j < H else 'Nd'
                    yield [(part(below, s, k), 1), (part(j, s, k), -BIG)], -inf, 0
    if DEEP:
        for s_ in range(e, g + 1):
            for k in ks:
                yield [(part('Ad', s_, k), 1), (part('Nd', s_, k), -1), (('vpar', 'r', s_, k), -2)], 0, 0
                if max(s_, lev[k]) <= H:
                    q = [('vb', 'dq', n_, s_, k) for n_ in (2, 3, 4, 5)]
                    for n_, qn in zip((2, 3, 4, 5), q):
                        yield [(part('Nd', s_, k), 1), (qn, -BIG)], -inf, n_ - 1     # Nd ≥ n ⇒ dq_n = 1
                    yield [(part('Ad', s_, k), 1), (part('Nd', s_, k), -(2 * H + 3)), (q[0], -2), (q[1], -4), (q[2], -6), (q[3], -BIGA)], -inf, 0
        for i in done:
            for c in [(i, k) for k in ks] + [(i - 1, k) for k in ks]:
                for ph in 'WGVS':
                    yield [(vp(ph, 'Ad', i, c), 1), (vp(ph, 'Nd', i, c), -1), (('vpar', ph, i, c[0], c[1]), -2)], 0, 0
    if X_REV and LV.VALLEY_X:
        for i in done:
            if i + 1 not in done:
                continue
            for k in ks:
                c = (i, k)
                xd = vb('d', i + 1, c)
                n2 = ('vxn2', i, k)
                big = 2 * M
                y = {ph: ('vxy', ph, i, k) for ph in 'WVS'}
                Si1 = vp('S', i, i + 1, c)
                yield [(n2, 1), (Si1, -1), (xd, -big)], -big, 0
                yield [(n2, 1), (Si1, -1), (xd, big)], 0, big
                Gi, Vi, Si = (vp(ph, i, i, c) for ph in 'GVS')
                yield [(n2, 1), (Gi, -1), (Vi, -1), (Si, -1), (y['W'], -big)], -big, inf
                yield [(n2, 1), (Si, -1), (y['V'], big)], -inf, big
                yield [(n2, 1), (Si, -1), (y['V'], -big)], -big, inf
                yield [(n2, 1), (Si, -1), (y['S'], big)], -inf, big
    if X_GEN:
        for i in done:
            if i + 1 not in done:
                continue
            cells = [(i, k) for k in ks]   # 段 i（高さ i と i+1 に共通）
            # 境目: (高さ, 名前, 種類, 自分の j, 相手の高さ, 許す相)
            marks = [
                (i + 1, 'sig', 'time', None, i, 'WVS'),
                (i + 1, 'd', 'down', i + 1, i, 'WVS'),
                (i + 1, 'e', 'incl', None, i, 'WVS'),
                (i, 'sig', 'time', None, i + 1, 'WGS'),
                (i, 'd', 'down', i, i + 1, 'WGS'),
                (i, 'e', 'incl', None, i + 1, 'WGVS'),
            ]
            ynames = {}
            for (hm, b, typ, selfj, ho, regs) in marks:
                for c in cells:
                    s, k = c
                    z = vb(b, hm, c)
                    ys = {R: ('vxy', 'g', b, hm, R, i, k) for R in regs}
                    ynames[(hm, b, c)] = ys
                    yield [(ys[R], 1) for R in regs] + [(z, -1)], 0, 0
                    for j in _js(s, H, deep=False):
                        own = lambda ph: vp(ph, j, hm, c)
                        if typ == 'time':
                            nb = [(own('W'), 1)]
                        elif typ == 'down':
                            nb = [(own('W'), 1), (own('G'), 1)]
                        else:
                            nb = [(own('W'), 1), (own('G'), 1), (own('V'), 1)]
                        for R in regs:
                            yR = ys[R]
                            before = [(vp(ph, j, ho, c), 1) for ph in 'WGVS' if RANK[ph] < RANK[R]]
                            incl = before + [(vp(R, j, ho, c), 1)]
                            # 下限: 前の相の下りは全部、境目より前
                            yield nb + [(n, -1) for n, _ in before] + [(yR, -BIG)], -BIG, inf
                            adj = 1 if (typ == 'down' and j == selfj) else 0
                            yield nb + [(n, -1) for n, _ in incl] + [(yR, BIG)], -inf, BIG - adj
                            # V の相: p_ho からの下りは入口 d_ho だけで、境目より前
                            if R == 'S' and BREAK == 's':   # わざと誤った行: S の相の下りは境目より前に無い
                                yield nb + [(n, -1) for n, _ in before] + [(yR, BIG)], -inf, BIG
                            if R == 'V' and (j == ho or BREAK == 'x'):
                                yield nb + [(n, -1) for n, _ in incl] + [(yR, -BIG)], -BIG, inf
            # 同じ高さの境目どうしの相の順（両方が段 i にあるとき）
            def rank(hm, b):
                return [(ynames[(hm, b, c)][R], RANK[R]) for c in cells for R in ynames[(hm, b, c)]]
            def present(hm, b):
                return [(vb(b, hm, c), 1) for c in cells]
            for hm in (i, i + 1):
                for b1, b2 in (('sig', 'd'), ('d', 'e')):
                    yield rank(hm, b1) + [(n, -cf) for n, cf in rank(hm, b2)] + [(n, 3) for n, _ in present(hm, b2)], -inf, 3
            # d_{i+1} の谷は高さ i の一つの相に収まる
            for R in 'WVS':
                yield [(ynames[(i + 1, 'e', c)][R], 1) for c in cells] + [(ynames[(i + 1, 'd', c)][R], -1) for c in cells], 0, 0
    if A_WIT:
        for i in done:
            h = i + 2
            if h > min(g, H):
                continue
            D2 = ('D2', i)
            cellsA = [(s, k) for s in (i + 2, i + 1, i, i - 1) for k in ks]
            ax = {c: vb('ax', i, c) for c in cellsA}
            yield [(ax[c], 1) for c in cellsA] + [(D2, -1)], 0, 0
            for c in cellsA:
                s, k = c
                yield [(ax[c], 1), (hit(s, k + 1), -1)], -inf, 0
                yield [(ax[c], 1), (hit(s - 1, k), 1)], -inf, 1
            def full(j, c):
                s, k = c
                if s >= i + 1:
                    return [(part(j, s, k), 1)]
                return [(vp(ph, j, i, c), 1) for ph in 'WGV']
            def aw(j, c): return vp('A', j, i, c)
            win = []
            for n, c in enumerate(cellsA):
                s, k = c
                cumA = [(ax[c2], 1) for c2 in cellsA[:n + 1]]
                cumA1 = [(ax[c2], 1) for c2 in cellsA[:n]]
                for j in _js(s, H):
                    big = BIGA if j == 'Ad' else BIG
                    F = full(j, c)
                    yield [(aw(j, c), 1)] + [(nm, -1) for nm, _ in F], -inf, 0
                    yield [(aw(j, c), 1)] + [(nm, -big) for nm, _ in cumA], -inf, 0
                    yield [(aw(j, c), 1)] + [(nm, -1) for nm, _ in F] + [(nm, -big) for nm, _ in cumA1], -big, inf
                    if j == 'Ad':
                        win.append((aw(j, c), 1))
                    elif j == 'Nd':
                        win.append((aw(j, c), -2 * h))
                    else:
                        win.append((aw(j, c), 2 * (j - h) + 1))
                yield [(aw('Ad', c), 1), (aw('Nd', c), -(2 * H + 3))], 0, inf
                yield [(aw('Ad', c), 1), (aw('Nd', c), -BIGA)], -inf, 0
                # 窓の外の残り（full − aw）も深部の面積は 2H+3 以上・Nd が 0 なら 0
                FA, FN = full('Ad', c), full('Nd', c)
                yield FA + [(aw('Ad', c), -1)] + [(nm, -(2 * H + 3)) for nm, _ in FN] + [(aw('Nd', c), 2 * H + 3)], 0, inf
                yield FA + [(aw('Ad', c), -1)] + [(nm, -BIGA) for nm, _ in FN] + [(aw('Nd', c), BIGA)], -inf, 0
                if DEEP:
                    yield [(aw('Ad', c), 1), (aw('Nd', c), -1), (('vpar', 'A', i, s, k), -2)], 0, 0
                # 鎖: x のセルでは x（高さ L_h）から、その後のセルではセルの始まりから
                xs = h - 1 if BREAK == 'a' else h
                for j in range(max(s, xs), H + 1):
                    below = j + 1 if j < H else 'Nd'
                    yield [(aw(below, c), 1), (aw(j, c), -BIG), (ax[c], BIG)], -inf, BIG
                a = max(s, lev[k])
                for j in range(a, H + 1):
                    below = j + 1 if j < H else 'Nd'
                    yield [(aw(below, c), 1), (aw(j, c), -BIG), (ax[c], -BIG)], -inf, 0
                    # x のセルの、始まりから x までの部分（full − aw）
                    Fb, Fj = full(below, c), full(j, c)
                    yield Fb + [(aw(below, c), -1)] + [(nm, -BIG) for nm, _ in Fj] + [(aw(j, c), BIG), (ax[c], BIG)], -inf, BIG
                # 始まり L_a から x の高さ L_h へ下るには、間の高さの下りが x より前に要る
                for j in range(a, h):
                    yield full(j, c) + [(aw(j, c), -1), (ax[c], -1)], 0, inf
            yield win + [(D2, -1)], 0, 0
            # x は谷の最後の下り e′ 以前（窓の重みの和が 1 なので [x,t) に下りがあり、t の前の最後の下りは e′）
            cells_i = [(i, k) for k in ks] + [(i - 1, k) for k in ks]
            off = 2 * len(ks)
            for n, c in enumerate(cells_i):
                yield [(ax[c2], 1) for c2 in cellsA[:off + n + 1]] + [(vb('e', i, c2), -1) for c2 in cells_i[:n + 1]], 0, inf


def _valley_rows2(lev, ks, e, g, H, M, part, hit):
    yield from _orig_valley_rows(lev, ks, e, g, H, M, part, hit)
    yield from _extra_rows(lev, ks, e, g, H, M, part, hit)


LV._valley_rows = _valley_rows2
solve = LV.solve
