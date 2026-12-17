"""(C) Case A (b)、(B₁) Case B(a) の (a-iii) の深い W（L₅ より下に潜る W）。bc_deep2.py と同じ塊の扱いを ba_auto の数え方に入れたもの。
骨組みは K ∈ {0..6}（0 = x、6 = 塊 1 つ）、x の時刻と塊を 1 つ以上含み、下り（全部数える）≤ MAXD。塊 p は (λ, β)（小さいとき全部試す）か big（β ≥ TBIG）。
python3 ba_deep.py K_NEED MAXD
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
T2S = tuple(sorted(int(t) for t in _os.environ['T2J'].split(','))) if _os.environ.get('T2J') else ()   # Type II の高さ（bc_auto と同じ扱い、複数ならカンマ区切り）
T2J = T2S if T2S else None
FRESH = _os.environ.get('FRESH') == '1'
W2 = _os.environ.get('W2', '')   # (C) Case A (b): W₂ の要求と (C) の x+1 の単位（bc_auto と同じ w2_option、(a-iii) だけ。--rev・--aii・--fxpre では使わない）
W2OFF = int(__import__('os').environ.get('W2OFF', '0'))   # 最小でない W₂: e₀ の要求を 1 下げる（[s₂, r₀) ≥ 3）
LEMB = _os.environ.get('LEMB') == '1'   # Type I D₂ の Lemma B（L₂ の B は x への記録の up、時刻 e2 = W の中で最初に x に来る直前 > s′）
HREQ = int(_os.environ.get('HREQ', '5'))
C2 = None   # 梯子 ILP に Lemma F′ を入れる
REVGE = int(_os.environ['REVGE']) if _os.environ.get('REVGE') else None   # 逆順で t ≥ REVGE をまとめて扱う
import os
REVT = tuple(int(v) for v in os.environ['REVT'].split(',')) if os.environ.get('REVT') else None   # 中間に x の谷: W_x の目標 −(13 + 5a + t)、t ∈ [REVT0, REVT1]
AII = '--aii' in sys.argv   # (d, d′) にも x の下り: 尾は P − 3k ≥ 9 だけ、k = 0 では L₁ の B はどの下りでもよい   # 'c': f_x = d、W = [s′, d−1] / 'b': f_x < d、W = [s′, f_x − 1]

from ba_auto import ilp, pre_bound   # FXPRE（Hmin = −1、CNTX1）を含む最新の ILP

def walks(maxd):
    out = []
    def rec(path, downs):
        if len(path) > 1 and path[-1] == 1 and (0 in path or FXPRE or REV) and 6 in path: out.append(tuple(path))
        if downs == maxd and path[-1] == 1: return
        k = path[-1]
        if downs < maxd and k < 6: rec(path + [k+1], downs+1)
        if k > 0: rec(path + [k-1], downs)
    rec([1], 0)
    return out

TBIG = int(_os.environ.get('TBIG', '12'))

def analyse(K, par):
    n = len(K) - 1
    ps = [q for q in range(n + 1) if K[q] == 6]
    pars = dict(zip(ps, par))
    isany = {q: pars[q] == 'any' for q in ps}   # 'any': 塊の値を条件ごとに別々に緩める（1 段目のふるい）。big と同じ扱いで、値の下限は (0, 0)、等式は「≥」
    isbig = {q: pars[q] in ('big', 'any') for q in ps}
    lb = {q: ((0, 0) if isany[q] else (0, TBIG) if isbig[q] else pars[q]) for q in ps}
    big = any(isbig.values())
    def X(q, b): return lb[q][1] + lb[q][0] * (6 - b)
    def ssum(s, r, b):
        sm = sum(b - K[q] for q in range(s, r))
        inb = [q for q in ps if s <= q < r]
        return sm - sum(X(q, b) for q in inb), any(isbig[q] for q in inb)
    def eq(s, r, b, c):
        v, hb = ssum(s, r, b)
        inb = [q for q in ps if s <= q < r]
        if any(isbig[q] and not isany[q] for q in inb): return False
        if any(isany[q] for q in inb): return v >= c
        return v == c
    area = sum(k - 1 for k in K) + sum(lb[q][1] + 5 * lb[q][0] for q in ps)
    nn = n + sum(lb[q][0] for q in ps)
    if not big and not REV and area < PLO + 1: return None
    if REV and not big and (area < 4 or (area - 4) % 3): return None
    z = K.index(0) if 0 in K else n + 1
    downs = [t for t in range(n) if K[t+1] == K[t] + 1]
    info = []
    for t in downs:
        h = K[t]
        r = next((q for q in range(t+1, n) if K[q] == h+1 and K[q+1] == h), n if h == 0 else None)
        base = h + 2
        dip = (K[t+2] == h) if t + 2 <= n else (h == 0)
        if h == 5:
            info.append(dict(t=t, h=h, r=r, inner=True, S=None, dip=False)); continue
        if base <= 5:
            inner = any(K[s] == base and eq(s, r, base, -1) for s in range(0, r))
        else:
            inner = False
            for p in ps:
                if p >= r: continue
                rest, hb = ssum(p + 1, r, 6)
                if hb: continue
                if rest + 1 >= 0 and (isbig[p] or rest + 1 <= lb[p][1]): inner = True
        v, hb = ssum(0, r, base)
        info.append(dict(t=t, h=h, r=r, inner=inner, S=((base, 1 + v, 'le') if hb else (base, 1 + v)), dip=dip))
    def b1_for(target):
        sig1 = [s for s in range(n+1) if K[s] == 1 and eq(s, n+1, 1, -target)]
        if not sig1: return None
        s0 = min(sig1)
        return next((d['t'] for d in info if d['h'] == 1 and d['t'] >= s0), None)
    b1k0 = b1_for(2); b1k1 = b1_for(1)
    e2 = z - 1
    sig2in = [s for s in range(e2) if K[s] == 2 and eq(s, e2, 2, -1)]
    Qv, _ = ssum(0, e2, 2); Q = -1 - Qv
    b2opts = []
    first2 = next((d['t'] for d in info if d['h'] == 2 and d['t'] < e2), None)
    if Q >= 0 and first2 is not None: b2opts.append((first2, Q, 0, False))
    if sig2in:
        s0 = min(sig2in)
        g = next((d['t'] for d in info if d['h'] == 2 and s0 <= d['t'] < e2), None)
        if g is not None: b2opts.append((g, 0, 0, False))
    b2opts.append((None, 0, max(Q, 0), True))
    if not sig2in and (Q != 0 or big): b2opts.append((None, 0, 0, False))
    if FXPRE: b2opts = [(None, 0, 0, False)]   # L₂ の B は s′ より前（x への記録の up）
    ks = list(range(0, K_NEED + 1)) if big else list(range(0, (area - PLO - 1)//3 + 1))
    opts = []
    if REV:   # 逆順: a = (A − 4)/3（big では β = TBIG、λ = 0 での値が下限、S は塊とともに増えるので 'ge'）、b ≤ BMAX と b ≥ ⌈REVGE/5⌉
        a_ = (area - 4) // 3
        v2, _ = ssum(0, n + 1, 2); v3, _ = ssum(0, n + 1, 3)
        bl = list(range(0, BMAX + 1)) if REVGE is None else [-(-REVGE // 5)]
        for b_ in bl:
            ge = big or REVGE is not None
            tgt = -(13 + 5*a_ + 5*b_)
            sx_in = (not ge) and any(K[s2] == 2 and eq(s2, n+1, 2, tgt) for s2 in range(n+1))
            wx = [] if sx_in else [((2, -tgt + v2, 'ge') if ge else (2, -tgt + v2))]
            if REVGE is not None and not big and any(K[s2] == 2 and ssum(s2, n+1, 2)[0] <= tgt for s2 in range(n+1)): wx_alt = True
            else: wx_alt = False
            w2r = []
            if W2 in ('both', 'e0'): w2r.append((2, -W2OFF + v2 + 4 + 5 * (a_ + b_ + 2) + 13, 'ge'))
            if W2 in ('both', 'e1'): w2r.append((3, v3 + 6 + 7 * (a_ + b_ + 2) + 19, 'ge'))
            opts.append((1, wx, w2r, a_ + b_ + 1))
            if wx_alt: opts.append((1, [], w2r, a_ + b_ + 1))
        ks = []
    for kk in ks:
        tgt = -(5*kk + 3)
        sx_in = any(K[s2] == 2 and eq(s2, n+1, 2, tgt) for s2 in range(n+1))
        v, hb = ssum(0, n+1, 2)
        wx = [] if sx_in else [((2, -tgt + v, 'le') if hb else (2, -tgt + v))]
        if big:
            w2r = []
            if W2 in ('both', 'e0'): w2r.append((2, -W2OFF + nn + 15 + 2*kk, 'ge'))
            if W2 in ('both', 'e1'): w2r.append((3, 2*nn + 26 + 4*kk, 'ge'))
            opts.append((kk, wx, w2r, kk)); continue
        P = area - 1
        if not ((P - 3*kk) in PBASE or (P - 3*kk) >= 18): continue
        Pc = P - 3 * kk
        pr = [((Pc - 4 - 3 * j) // 5, j) for j in range(0, max(Pc, 0)) if Pc - 4 - 3 * j >= 5 and (Pc - 4 - 3 * j) % 5 == 0]
        if not pr: continue
        jmin = min(j for a, j in pr); lmin = min(3 + 2 * a + 2 * j for a, j in pr)
        tl2 = max(12, Pc - 2 + lmin); tl3 = max(17, Pc - 2 + 2 * lmin)
        w2r = []
        if W2 in ('both', 'e0'): w2r.append((2, -W2OFF + (nn + 1 - area) + 4 + 5 * kk + tl2 + 8, 'ge'))
        if W2 in ('both', 'e1'): w2r.append((3, (2 * (nn + 1) - area) + 6 + 7 * kk + tl3 + 11, 'ge'))
        opts.append((kk, wx, w2r, kk + jmin))
    if not opts: return None
    global C2
    C2 = None if (FXPRE or not LEMB) else (sum(max(0, K[q] - 2) for q in range(0, e2)) - sum(1 for q in range(0, e2) if K[q] == 1) + sum(lb[q][1] + 3 * lb[q][0] for q in ps if q < e2))
    wlev = set(K[t] for t in range(n) if K[t+1] == K[t] + 1)
    implied = tuple(h for h in (1, 2, 3) if (h + 2) not in wlev)
    worst = None
    for kk, wx, w2r, e in opts:
        b1 = b1k0 if kk == 0 else b1k1
        for b1use in ([b1] if b1 is not None else [None]) + ([None] if (FXPRE and b1 is not None) else []):
            for (b2use, q, t1, d2pre) in b2opts:
                free = [d for d in info if not d['inner']]
                for choice in itertools.product([0, 1], repeat=len(free)):
                    chosen = {d['t']: c for d, c in zip(free, choice)}
                    units = 0; reqs = []; ok = True
                    for d in info:
                        A = d['inner'] or chosen.get(d['t'], 0) == 1
                        B = (d['t'] == b1use) or (d['t'] == b2use)
                        if A and B:
                            if not d['dip']: ok = False; break
                            u = 0
                        elif A or B: u = 1
                        else: u = 4
                        units += u
                        if A and not d['inner'] and d['h'] + 2 <= HREQ: reqs.append(d['S'])
                    if not ok: continue
                    zero = (-1, 0) if FXPRE else (1,) + (() if d2pre else (2,))
                    tot = units + e + pre_bound(reqs + wx + w2r, zero, q, K_NEED - units - e, implied, t1, None, C2)
                    if worst is None or tot < worst[0]:
                        worst = (tot, units, reqs + wx, b1use, b2use, q, t1, d2pre, kk)
                    if tot < K_NEED: return worst
    return worst

if __name__ == '__main__':
    one = [(0, 0)] + [(lam, beta) for lam in range(2, 2 * TBIG + 1, 2) for beta in range(lam // 2, min(TBIG, (lam // 2) ** 2 + 1))] + ['big']
    W = walks(MAXD) if not _os.environ.get('SKEL') else [tuple(int(v) for v in l.split()) for l in open(_os.environ['SKEL']) if l.strip()]
    print('骨組みの数', len(W), flush=True)
    bad = 0; checked = 0
    for K in W:
        lo = None; nb = []
        for par in ([('any',) * K.count(6)] if _os.environ.get('STAGE1') == '1' else itertools.product(one, repeat=K.count(6))):
            res = analyse(K, par)
            if res is None: continue
            if lo is None or res[0] < lo[0]: lo = (res[0], par, res)
            if res[0] < K_NEED: nb.append(par)
        if lo is None: continue
        checked += 1
        if nb:
            bad += 1
            print('届かない', ' '.join(map(str, K)), '最小', lo[0], lo[1], '届かない組の数', len(nb), nb[:6], flush=True)
    print('調べた骨組み', checked, '届かない骨組み', bad)
