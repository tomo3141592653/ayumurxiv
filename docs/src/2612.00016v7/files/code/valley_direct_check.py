"""_valley_rows の各行を、実際の語の値（rpart・rhit・D₂ と、実際の σ_min・払い先 d・谷の最後の下り e′ から作った相の分配）で直接評価する。
ILP ≤ 実際 の検査より強い: 行が実際の語を一つでも弾けば、その行が出る。
python valley_direct_check.py 種 本数"""
import random, sys, os
sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
from fast_inspect import analyse
import ladder_ilp_rec_valley as LV
seed = int(sys.argv[1]); N = int(sys.argv[2])
H = int(os.environ.get('H', 7)); REC = int(os.environ.get('REC', 9)); g = REC - 2; M = 200
random.seed(seed)
viol = {}; nd2 = nfold = nnon = done = nx = 0
while done < N:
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
    phase_of = {}; dsave = {}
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
            dsave[i] = d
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
    part = lambda j, s, k: ('rpart', j, s, k)
    hit = lambda s, k: ('rhit', s, k)
    for row_no, (terms, lo, hi) in enumerate(LV._valley_rows(lev, ks, e, g, H, M, part, hit)):
        x = sum(cf * val[nm] for nm, cf in terms)
        if not (lo - 1e-9 <= x <= hi + 1e-9):
            key = (tuple(sorted({(nm[0], nm[1]) if nm[0] in ('vp', 'vb') else nm[0] for nm, _ in terms}, key=str)), lo, hi)
            viol.setdefault(str(key), []).append((w[:T + 1], pts, terms[:6], x))
    done += 1
print('語', done, 'D₂ の高さ（L3..）', nd2, '折り返し', nfold, '折り返しでない', nnon, 'd_{i+1} が段 i にある例', nx)
print('弾いた行の種類', len(viol))
for k, v in viol.items():
    print(len(v), k, v[0])
