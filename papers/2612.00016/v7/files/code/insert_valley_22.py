"""22 の語（12/11 09:42、ilp_literal.py の最良）の無払いの下り 311（x−4）と 326（x−3）の戻りに
最小の谷を植えて、帯の合計（W + 前置き + 固定 274）が 17 を割るかを数える。
採点は cB_decompose.py と同じ規則（fast_inspect.analyse、帯 [x−5, x+1]、Case B の x=15）。
python code/insert_valley_22.py  （recaman/ で実行）
"""
import sys, itertools
sys.path.insert(0, 'code')
from fast_inspect import analyse

X = 15
W17 = open('cB_word17s.txt').read().strip()
PRE22 = '--+-+-+----++++++--++-----++++++--++-+++'
A0 = 294                                   # 前置きの始まり（17 の語の t5）
V22 = W17[:A0] + PRE22 + W17[298:]


def unit(c):
    return 4 if c == 0 else (1 if c == 1 else 0)


def score(v):
    """cB_decompose と同じ数え方。x=15 が Case B で見つからなければ None。
    返り値: (合計, 固定(<294), 前置き[294,s′), W(≥s′), s′, {時刻: (高さ−x, 払い, 単位)})"""
    w = v + '+' * 20
    u, P, cnt, kind, first, T1t, T2 = analyse(w)
    x = X
    if not all(h in T1t for h in (x, x + 1, x + 2)):
        return None
    d1, d2 = T1t[x + 1], T1t[x + 2]
    tau0 = first[x + 2] - 1
    T1 = max(d1, tau0); t = d2 + 1
    s2 = next((s for s in range(t) if u[s] == x and P[t] - P[s] - (t - s) * x == -1), None)
    if s2 is None or not s2 < T1:
        return None                         # Case A
    sp = next((s for s in range(d1 + 1) if u[s] == x - 1 and P[d1 + 1] - P[s] - (d1 + 1 - s) * (x - 1) == -1), None)
    fixed = pre = W = 0; det = {}
    for i in range(len(w)):
        if w[i] == '-' and x - 5 <= u[i] <= x + 1:
            un = unit(cnt[i]); det[i] = (u[i] - x, kind[i] or '-', un)
            if i < A0: fixed += un
            elif sp is not None and i < sp: pre += un
            else: W += un
    return fixed + pre + W, fixed, pre, W, sp, det


def show(label, v, ref=None):
    r = score(v)
    if r is None:
        print(f'{label:44s} Case B でない / x=15 なし'); return None
    tot, fx, pre, W, sp, det = r
    print(f'{label:44s} 合計 {tot:2d}  = W {W} + 固定 {fx} + 前置き {pre}   s′ {sp}')
    return r


def unpaid(det, lo, hi):
    return [f'{i}(x{h:+d})' for i, (h, k, un) in sorted(det.items()) if lo <= i < hi and un == 4]


if __name__ == '__main__':
    # 1. 22 の語の再現
    print('== 1. 22 の語の再現 ==')
    r = show('22 の語', V22)
    tot, fx, pre, W, sp, det = r
    print('  前置きの帯の下り:', ' '.join(f'{i}:x{h:+d}:{k}:{un}' for i, (h, k, un) in sorted(det.items()) if A0 <= i < sp))
    print('  W の帯の下り   :', ' '.join(f'{i}:x{h:+d}:{k}:{un}' for i, (h, k, un) in sorted(det.items()) if i >= sp))
    print('  17 の語（参照）:', score(W17)[:5])
    assert tot == 22

    # 2. 植える候補（net 0 の置き換えだけ。後ろの高さは変わらない）
    #   311 の下り（11→10）の戻りの上り 314（10→11）、谷底 313 は高さ 9 = L6
    #   326 の下り（12→11）の戻りの上り 329（11→12）、谷底 328 は高さ 10 = L5
    def rep(v, a, b, s):   # v[a:b] を s に置き換える
        assert sum(1 if c == '+' else -1 for c in v[a:b]) == sum(1 if c == '+' else -1 for c in s)
        return v[:a] + s + v[b:]
    C311 = [   # (名前, 置き換え区間, 新しい文字列)  元の v[311:315] = '--++'（11,10,9,10,11）
        ('311a 谷底 9 に L6/L7 の谷 9→8→9', 311, 315, '--' + '-+' + '++'),
        ('311b 谷底 9 に L6→L8 の谷', 311, 315, '--' + '--++' + '++'),
        ('311c 谷底 9 に L6/L7 の谷 2 回', 311, 315, '--' + '-+-+' + '++'),
        ('311d 8 まで潜り終端に 8→7→8（L7/L8）', 311, 315, '---' + '-+' + '+++'),
        ('311e 7 まで潜り戻りの 9 で 9→8→9', 311, 315, '----++' + '-+' + '++'),
        ('311f 6 まで潜り戻りの 9 で 9→8→9', 311, 315, '-----+++' + '-+' + '++'),
        ('311g 戻りの 10 で 10→9→10（L5/L6）', 311, 315, '--+' + '-+' + '+'),
        ('311h 戻りの 10 で L5/L6 + 谷底 L6/L7', 311, 315, '---++' + '-+' + '+'),
    ]
    C326 = [   # 元の v[326:330] = '--++'（12,11,10,11,12）
        ('326a 戻りの 10 で 10→9→10（L5/L6）', 326, 330, '--' + '-+' + '++'),
        ('326b 谷底 10 に L6/L7 まで（10→8→10）', 326, 330, '--' + '--++' + '++'),
        ('326c 9 まで潜り終端に 9→8→9（L6/L7）', 326, 330, '---' + '-+' + '+++'),
        ('326d 8 まで潜り戻りの 9 で 9→8→9', 326, 330, '----++' + '-+' + '++'),
        ('326e 8 まで潜り戻りの 10 で 10→9→10', 326, 330, '----+++' + '-+' + '+'),
        ('326f 7 まで潜り戻りの 10 で 10→9→10', 326, 330, '-----++++' + '-+' + '+'),
        ('326g 9 まで潜り戻りの 10 で 10→9→10', 326, 330, '---++' + '-+' + '+'),
        ('326h 9 まで潜り、9→8→9、戻りの 10 で 10→9→10', 326, 330, '---' + '-+' + '++' + '-+' + '+'),
    ]
    print('\n== 2. 311 の戻りに植える ==')
    res = []
    for name, a, b, s in C311:
        v = rep(V22, a, b, s); r = show(name, v)
        if r: print('    無払い（前置き）:', unpaid(r[5], A0, r[4])); res.append((r[0], name, v))
    print('\n== 2. 326 の戻りに植える ==')
    for name, a, b, s in C326:
        v = rep(V22, a, b, s); r = show(name, v)
        if r: print('    無払い（前置き）:', unpaid(r[5], A0, r[4])); res.append((r[0], name, v))
    print('\n== 2. 両方（326 を先に置き換えてから 311） ==')
    for (n1, a1, b1, s1), (n2, a2, b2, s2) in itertools.product(C311, C326):
        v = rep(rep(V22, a2, b2, s2), a1, b1, s1)
        r = score(v)
        if r is None: print(f'{n1[:4]}+{n2[:4]}  Case B でない'); continue
        print(f'{n1[:4]}+{n2[:4]}  合計 {r[0]:2d} = W {r[3]} + 固定 {r[1]} + 前置き {r[2]}  無払い {unpaid(r[5], A0, r[4])}')
        res.append((r[0], n1[:4] + '+' + n2[:4], v))

    # 3. 軽い掃引: 前置きの各時刻に net 0 の短い語（長さ 2,4,6）を一つ挿す、と 311/326 付近に二つ挿す
    print('\n== 3. 掃引（前置きの各時刻に長さ ≤6 の net 0 の語を一つ挿す） ==')
    bal = [''.join(p) for n in (2, 4, 6) for p in itertools.product('+-', repeat=n) if p.count('+') == n // 2]
    single = []
    for t in range(A0, A0 + len(PRE22) + 1):
        for s in bal:
            v = V22[:t] + s + V22[t:]; r = score(v)
            if r: single.append((r[0], t, s, r))
    single.sort(key=lambda z: z[0])
    print('  試した数', len(range(A0, A0 + len(PRE22) + 1)) * len(bal), ' Case B のまま', len(single),
          ' 最小', single[0][0], ' 17 以下', sum(1 for z in single if z[0] <= 17), ' 16 以下', sum(1 for z in single if z[0] <= 16))
    for tot, t, s, r in single[:8]:
        print(f'   合計 {tot}  時刻 {t} に {s}（高さ {sum(1 if c=="+" else -1 for c in V22[:t])}）  W {r[3]} 前置き {r[2]}  無払い {unpaid(r[5], A0, r[4])}')
    print('\n== 3. 掃引（時刻 311..316 と 326..331 に長さ ≤4 の語を一つずつ） ==')
    bal4 = [s for s in bal if len(s) <= 4]
    pair = []
    for t1 in range(311, 317):
        for t2 in range(326, 332):
            for s1 in bal4:
                for s2 in bal4:
                    v = V22[:t2] + s2 + V22[t2:]; v = v[:t1] + s1 + v[t1:]
                    r = score(v)
                    if r: pair.append((r[0], t1, s1, t2, s2, r))
    pair.sort(key=lambda z: z[0])
    print('  試した数', 36 * len(bal4) ** 2, ' Case B のまま', len(pair), ' 最小', pair[0][0],
          ' 16 以下', sum(1 for z in pair if z[0] <= 16))
    for tot, t1, s1, t2, s2, r in pair[:8]:
        print(f'   合計 {tot}  {t1} に {s1} ・ {t2} に {s2}  W {r[3]} 前置き {r[2]}  無払い {unpaid(r[5], A0, r[4])}')

    allv = [(z[0], 'sweep1') for z in single] + [(z[0], 'sweep2') for z in pair] + [(z[0], z[1]) for z in res]
    best = min(allv)
    print('\n全候補の最小', best)
    below = [z for z in res if z[0] <= 16] + [(z[0], f'sweep1 {z[1]} {z[2]}', V22[:z[1]] + z[2] + V22[z[1]:]) for z in single if z[0] <= 16]
    if below:
        below.sort(key=lambda z: z[0])
        open('code/insert_valley_22_below17.txt', 'w').write('\n'.join(f'{a}\t{b}\t{c}' for a, b, c in below) + '\n')
        print('16 以下の語を code/insert_valley_22_below17.txt に保存', len(below))
    else:
        print('17 を割る語（合計 ≤16）は無し')


def phase4():
    """挿す・伸ばすと W の要求の窓の和（前置きを通る窓）が動いて W が 7 → 13〜19 に崩れる（上の結果）。
    そこで「同じ長さ・同じ正味・同じ面積 Σu」の置き換えだけにする: 置き換え区間を丸ごと含む窓の和は全部保たれる。
    前置き [294, 334) の中の区間 [a, b)（長さ ≤ LMAX）を、条件を満たす別の文字列に置き換えて全部数える。"""
    import os
    LMAX = int(os.environ.get('LMAX', 12))
    base = score(V22); u0 = [0]
    for c in V22: u0.append(u0[-1] + (1 if c == '+' else -1))
    out = []; n = 0
    for a in range(A0, A0 + len(PRE22)):
        for b in range(a + 2, min(A0 + len(PRE22), a + LMAX) + 1):
            seg = V22[a:b]; L = b - a
            net = u0[b] - u0[a]; area = sum(u0[a:b])
            for pos in itertools.combinations(range(L), (L + net) // 2):
                if (L + net) % 2: break
                s = ['-'] * L
                for p in pos: s[p] = '+'
                s = ''.join(s)
                if s == seg: continue
                h = u0[a]; ar = 0
                for c in s: ar += h; h += 1 if c == '+' else -1
                if ar != area: continue
                n += 1
                v = V22[:a] + s + V22[b:]; r = score(v)
                if r: out.append((r[0], a, b, s, r))
    print(f'\n== 4. 同じ長さ・正味・面積の置き換え（区間長 ≤{LMAX}、前置き [294,334) の中） ==')
    print('  試した数', n, ' Case B のまま', len(out))
    def paid(r, t): return r[5].get(t, (0, '', 4))[2] < 4
    for lab, f in [('全部', lambda r: True), ('311 が払われる', lambda r: paid(r, 311)),
                   ('326 が払われる', lambda r: paid(r, 326)), ('両方払われる', lambda r: paid(r, 311) and paid(r, 326))]:
        sub = sorted((z for z in out if f(z[4])), key=lambda z: z[0])
        if not sub: print(f'  {lab}: 0 件'); continue
        print(f'  {lab}: {len(sub)} 件、最小 {sub[0][0]}、16 以下 {sum(1 for z in sub if z[0] <= 16)}、22 未満 {sum(1 for z in sub if z[0] < 22)}')
        for tot, a, b, s, r in sub[:5]:
            print(f'     合計 {tot} = W {r[3]} + 固定 {r[1]} + 前置き {r[2]}  [{a},{b}) {V22[a:b]} → {s}  無払い {unpaid(r[5], A0, r[4])}  W の無払い {unpaid(r[5], r[4], 10**9)}')
    return out


if __name__ == '__main__':
    out4 = phase4()
    b16 = [z for z in out4 if z[0] <= 16]
    if b16:
        b16.sort(key=lambda z: z[0])
        with open('code/insert_valley_22_below17.txt', 'a') as f:
            for tot, a, b, s, r in b16: f.write(f'{tot}\tphase4 [{a},{b}) {s}\t{V22[:a] + s + V22[b:]}\n')
        print('phase4: 16 以下の語を保存', len(b16))
    else:
        print('phase4: 17 を割る語（合計 ≤16）は無し')
