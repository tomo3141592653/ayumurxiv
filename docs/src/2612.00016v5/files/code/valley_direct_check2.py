"""valley_direct_check.py の写しで、ladder_ilp_rec_valley2 の足した行（VALLEY_XREV・XGEN・AWIT・CHAIN）も評価する。
足した変数の実際の値: n′（vxn2）、境目の相の二値（vxy g …）、A の証人 x のセル（vb ax）と [x,t) の下りの本数（vp A …）。
x は D₂ の下り d の谷の戻りの上り t（u_t = p−1 → p）について、u_x = p−2 で Σ_{[x,t)} (u − (p−2)) = −1 の一番早い時刻（fast_inspect の A の払いと同じ）。
以下は元の説明。
_valley_rows の各行を、実際の語の値（rpart・rhit・D₂ と、実際の σ_min・払い先 d・谷の最後の下り e′ から作った相の分配）で直接評価する。
ILP ≤ 実際 の検査より強い: 行が実際の語を一つでも弾けば、その行が出る。
python valley_direct_check.py 種 本数"""
import random, sys, os
sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
from fast_inspect import analyse
import ladder_ilp_rec_valley2 as LV2
import ladder_ilp_rec_valley as LV
seed = int(sys.argv[1]); N = int(sys.argv[2])
H = int(os.environ.get('H', 7)); REC = int(os.environ.get('REC', 9)); g = REC - 2; M = 200
random.seed(seed)
nrows = 0
WORDS = open(os.environ['WORDS']).read().split() if os.environ.get('WORDS') else None
from collections import Counter
nreg = Counter()
viol = {}; nd2 = nfold = nnon = done = nx = naw = 0
while done < N:
    if WORDS:   # 語の束（valley_nonw_words.py の出力）から引く
        w = random.choice(WORDS)
    else:
        n = random.randint(40, 160)
        w = ''.join(random.choice('+-') for _ in range(n)) + '+' * 40
    u, P, cnt, kind, first, T1t, T2 = analyse(w)
    tops = [t for t in range(1, len(w)) if u[t] == max(u[:t + 1]) and u[t] >= g]
    if not tops: continue
    T = random.choice(tops); top = u[T]
    Lh = lambda j: top + 1 - j          # L 番号 → 高さ
    Lj = lambda h: top + 1 - h          # 高さ → L 番号
    FR = first[Lh(g)]
    if FR >= T: continue
    # 端点: R（F(L_g)）、間の乱択の時刻 0〜5 個、T
    inner = sorted(random.sample(range(FR + 1, T), min(T - FR - 1, random.randint(0, int(os.environ.get("NPT", 5))))))
    pts = [FR] + inner + [T]
    lev = [Lj(u[t]) for t in pts]
    start, stop = 0, len(pts) - 1
    e = max(1, lev[stop])
    if g - e < 4: continue
    ks = range(start, stop)
    val = {}
    def stage_of(t):
        for s in range(e, g + 2):
            lo = first.get(Lh(s), 10**9) if s <= g else -1
            hi = first.get(Lh(s - 1), 10**9) if s > e else 10**9
            if s == g + 1: lo, hi = -1, first[Lh(g)]
            if lo <= t < hi: return s
    def iv(t):
        for k in ks:
            if pts[k] <= t < pts[k + 1]: return k
    for k in range(start, stop + 1):
        for s in range(e, g + 1):
            val[('rhit', s, k)] = int(first.get(Lh(s), 10**9) <= pts[k])
    downs = [t for t in range(FR, T) if w[t] == '-']
    for k in ks:
        for s in range(e, g + 2):
            for j in [*range(e, H + 1), 'Nd', 'Ad']: val[('rpart', j, s, k)] = 0
    for t in downs:
        s, k, j = stage_of(t), iv(t), Lj(u[t])
        if j > H:
            val[('rpart', 'Nd', s, k)] += 1; val[('rpart', 'Ad', s, k)] += 2 * j + 1
        else:
            val[('rpart', j, s, k)] += 1
    phase_of = {}; dsave = {}; marks = {}
    for i in range(max(e + 2, 0), min(g, H) + 1):
        p = Lh(i)
        cells = [(i, k) for k in ks] + [(i - 1, k) for k in ks]
        dd = [t for t in downs if u[t] == p and len(kind[t]) >= 2 and 'B' in kind[t] and 'A' in kind[t]]
        D2 = 1 if dd else 0
        assert len(dd) <= 1
        val[('D2', i)] = D2
        for c in cells:
            for b in ('sig', 'd', 'e'): val[('vb', b, i) + c] = 0
            for j in [*range(i - 1, H + 1), 'Nd', 'Ad']:
                for ph in 'WGVS': val[('vp', ph, j, i) + c] = 0
        if D2:
            d = dd[0]; nd2 += 1
            tau = first[p + 2] - 1
            assert d < tau and u[tau] == p + 1
            # 最早の証人
            sig = next(s for s in range(first[p], tau) if u[s] == p and sum(u[x] - p for x in range(s, tau)) == -1)
            fd = next(t for t in range(sig, tau) if w[t] == '-' and u[t] == p)
            assert fd == d, (w, i, d, fd)
            if d == first[p]: nfold += 1
            else: nnon += 1
            er = next(t for t in range(d + 1, len(w) + 1) if u[t] == p)
            ep = max(t for t in range(d, er) if w[t] == '-')
            dsave[i] = d; marks[i] = (sig, d, ep)
            for b, t in (('sig', sig), ('d', d), ('e', ep)):
                val[('vb', b, i, stage_of(t), iv(t))] = 1
        for t in downs:
            s = stage_of(t)
            if s not in (i, i - 1): continue
            k = iv(t); j = Lj(u[t])
            if not D2 or t < sig: ph = 'W'
            elif t < d: ph = 'G'
            elif t <= ep: ph = 'V'
            else: ph = 'S'
            phase_of[(i, t)] = ph
            if j > H:
                val[('vp', ph, 'Nd', i, s, k)] += 1; val[('vp', ph, 'Ad', i, s, k)] += 2 * j + 1
            else:
                val[('vp', ph, j, i, s, k)] += 1
    for i in range(max(e + 2, 0), min(g, H)):
        for k in ks:
            c = (i, k)
            val[('vxn', i, k)] = val[('vp', 'W', i, i + 1) + c] + val[('vp', 'G', i, i + 1) + c]
            for ph in 'WVS': val[('vxy', ph, i, k)] = 0
            x = dsave.get(i + 1)
            if x is not None and stage_of(x) == i and iv(x) == k:
                nreal = sum(1 for t in downs if stage_of(t) == i and iv(t) == k and u[t] == Lh(i) and t < x)
                assert nreal == val[('vxn', i, k)], (nreal, val[('vxn', i, k)])
                val[('vxy', phase_of[(i, x)], i, k)] = 1; nx += 1
    # --- 足した行の変数 ---
    def region(t, ho):
        if ho not in marks: return 'W'
        sg, dd_, ee = marks[ho]
        return 'W' if t < sg else 'G' if t < dd_ else 'V' if t <= ee else 'S'
    vrange = list(range(max(e + 2, 0), min(g, H) + 1))
    nonW = False
    for i in vrange:
        if i + 1 not in vrange: continue
        for k in ks:
            val[('vxn2', i, k)] = val[('vp', 'S', i, i + 1, i, k)]
        for (hm, b, ho, regs) in ((i + 1, 'sig', i, 'WVS'), (i + 1, 'd', i, 'WVS'), (i + 1, 'e', i, 'WVS'),
                                  (i, 'sig', i + 1, 'WGS'), (i, 'd', i + 1, 'WGS'), (i, 'e', i + 1, 'WGVS')):
            for k in ks:
                for R in regs: val[('vxy', 'g', b, hm, R, i, k)] = 0
            if hm in marks:
                t = marks[hm][('sig', 'd', 'e').index(b)]
                if stage_of(t) == i:
                    R = region(t, ho)
                    assert R in regs, (hm, b, R, regs, w)
                    val[('vxy', 'g', b, hm, R, i, iv(t))] = 1; nreg[(b, 'i+1' if hm == i + 1 else 'i', R)] += 1; nonW |= R != 'W'
    for i in vrange:
        h = i + 2
        if h > min(g, H): continue
        cellsA = [(s, k) for s in (i + 2, i + 1, i, i - 1) for k in ks]
        for (s, k) in cellsA:
            val[('vb', 'ax', i, s, k)] = 0
            for j in [*range(s, H + 1), 'Nd', 'Ad']: val[('vp', 'A', j, i, s, k)] = 0
        if i in marks:
            p = Lh(i); d = marks[i][1]
            assert 'A' in kind[d]
            er = next(t for t in range(d + 1, len(w) + 1) if u[t] == p)
            t = er - 1
            assert u[t] == p - 1 and w[t] == '+'
            x = next(s for s in range(0, t) if u[s] == p - 2 and sum(u[y] - (p - 2) for y in range(s, t)) == -1)
            sx = stage_of(x)
            assert sx in (i + 2, i + 1, i, i - 1), (sx, i)
            val[('vb', 'ax', i, sx, iv(x))] = 1; naw += 1
            for y in downs:
                if x <= y < t:
                    s, k, j = stage_of(y), iv(y), Lj(u[y])
                    assert s in (i + 2, i + 1, i, i - 1)
                    if j > H:
                        val[('vp', 'A', 'Nd', i, s, k)] += 1; val[('vp', 'A', 'Ad', i, s, k)] += 2 * j + 1
                    else:
                        val[('vp', 'A', j, i, s, k)] += 1
    # 深部の面積の偶奇と本数の二値（VALLEY_DEEP）
    for nm in list(val):
        if nm[0] == 'rpart' and nm[1] == 'Ad':
            _, _, s_, k_ = nm
            dA, dN = val[nm], val[('rpart', 'Nd', s_, k_)]
            assert (dA - dN) % 2 == 0; val[('vpar', 'r', s_, k_)] = (dA - dN) // 2
            for n_ in (2, 3, 4, 5): val[('vb', 'dq', n_, s_, k_)] = int(dN >= n_)
        if nm[0] == 'vp' and nm[2] == 'Ad':
            _, ph, _, i_, s_, k_ = nm
            dA, dN = val[nm], val[('vp', ph, 'Nd', i_, s_, k_)]
            assert (dA - dN) % 2 == 0; val[('vpar', ph, i_, s_, k_)] = (dA - dN) // 2
    if os.environ.get('ONLY_NONW') == '1' and not nonW: continue   # 境目が相手の W 以外の相にある語だけを数える（XGEN の行を効かせる）
    part = lambda j, s, k: ('rpart', j, s, k)
    hit = lambda s, k: ('rhit', s, k)
    for row_no, (terms, lo, hi) in enumerate(LV2._valley_rows2(lev, ks, e, g, H, M, part, hit)):
        nrows += 1
        x = sum(cf * val[nm] for nm, cf in terms)
        if not (lo - 1e-9 <= x <= hi + 1e-9):
            key = (tuple(sorted({(nm[0], nm[1]) if nm[0] in ('vp', 'vb') else nm[0] for nm, _ in terms}, key=str)), lo, hi)
            viol.setdefault(str(key), []).append((w[:T + 1], pts, terms[:6], x))
    done += 1
print('語', done, 'D₂ の高さ（L3..）', nd2, '折り返し', nfold, '折り返しでない', nnon, 'd_{i+1} が段 i にある例', nx, 'A の証人を置いた D₂', naw, '行の数（延べ）', nrows)
print('境目の相（段 i にある境目の、相手の高さの分配での相）', dict(nreg))
print('弾いた行の種類', len(viol))
for k, v in viol.items():
    print(len(v), k, v[0])
