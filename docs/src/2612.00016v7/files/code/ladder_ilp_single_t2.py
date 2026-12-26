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
import sys, itertools
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds

def solve(reqs, zero=(), H=5, M=200, verbose=False, lastmin=None, implied=(), totmin=None, Hmin=1, count=None, fresh=False, t2=None, outj=None, t2x=False, before=()):
    # before: (i, k) の組。要求 i の時刻が要求 k より前の並びだけを試す
    # t2x（t2 = outj + 1 ≥ 3 のとき）: f = f_{L_{t2−2}} を区切りとして並びに混ぜる（f より前は L_{t2−1} 以下）、
    # Eq = A₋(L_{t2}) − 4 ≥ 0 を目的関数に足し、窓の中の L_{outj} の下り ≤ Eq + 3、
    # Computation 1: f より前の L_{outj} の要求 w で Eq = 0 かつ [w, f) に窓の外の下りが無ければ A_{outj}([w, f)) ≤ 11（2026-12-07 agy の案）
    # outj: この高さの下りは「q = L_{outj+1} の B 窓の外と分かるもの」だけ数える（Lemma TII。窓は f_{L_{outj−1}} より前で終わる）
    # t2: その高さ L_{t2} が Type II（深い入口が D₂ になりうる、補題 D はそこで使わない）
    # fresh: Lemma F′（h−2 に一度来た後の h の下りは B を受けない＝D₂ にならない）を区間ごとに入れる
    # Hmin < 1: T より前に L₁ より上（L₀ = x, L₋₁ = x+1）へ出てよい。恒等式 (E) はそのまま成り立つ（乱択で確認）。
    # count: 単位に数える高さ（既定 1..H）
    HS = list(range(Hmin, H+1)); CNT = set(count) if count is not None else set(range(1, H+1))
    best = None; bestord = None
    fb = t2 - 2 if (t2x and outj is not None and t2 is not None and t2 == outj + 1 and t2 >= 3) else None
    MA = 10**6   # Computation 1 の big-M（m ≤ M = 200、Ad ≤ M² のもとで A はこれを超えない）
    items = list(range(len(reqs))) + (['F'] if fb is not None else [])
    for order in itertools.permutations(items):
        pre_f = False; fpos = None
        if fb is not None:
            fp = order.index('F')
            if fp == 0:
                pre_f = True; order = order[1:]          # f ≤ p0: 全区間が f より後
            else:
                if any(reqs[i][0] <= fb for i in order[:fp]): continue   # f より前は L_{fb} に来ていない
                fpos = fp
        if any(order.index(i) > order.index(k) for i, k in before): continue
        R = [reqs[i] if i != 'F' else ('F',) for i in order]
        r = len(R)
        lev = [(fb if q[0] == 'F' else q[0]) for q in R] + [1]          # 区間 k の端: lev[k] → lev[k+1]
        # 変数: m[h,k] (h=1..H), z[h,k], deep[h,k], Nd[k], Ad[k], zd[k], D2[h]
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
        if outj is not None:
            for k in range(r): v(('o',k))
        if fresh:
            for h in HS:
                for k in range(r): v(('D2k',h,k))
        if fb is not None:
            v(('Eq',))
            for k in range(r): v(('yw',k))
        vq = fb is not None and fresh and t2 <= H
        if vq:
            for k in range(r): v(('bm',k))
        n = len(idx)
        A = []; lo = []; hi = []
        def row(coef, l, u):
            a = np.zeros(n)
            for name, c in coef: a[idx[name]] += c
            A.append(a); lo.append(l); hi.append(u)
        INF = np.inf
        # (E)
        for i, q in enumerate(R):
            if q[0] == 'F': continue
            j, S = q[0], q[1]; ge = len(q) > 2 and q[2] == 'ge'   # (j, S, 'ge'): 和が −S 以下（S 以上の全部をまとめて扱う緩和）
            coef = []
            for k in range(i, r):
                for h in HS: coef.append((('m',h,k), 2*(h-j)+1))
                coef.append((('Ad',k), 1)); coef.append((('Nd',k), -2*j))
            rhs = S + (j-1)*(j-2)//2
            row(coef, rhs, INF if ge else rhs)
        for k in range(r):
            a, b = lev[k], lev[k+1]
            row([(('Ad',k),1),(('Nd',k),-13)], 0, INF)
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
                # 上の端より上でしか下りは起きない範囲の外は 0（L_h の下りは L_h まで行くことが要る; 行けるのは常に可）
                # (D)
                row([(('dp',h,k),1),(('m',h,k),-1)], -INF, 0)
                row([(('dp',h,k),1)], 0, 1)
                if a <= h and h != t2:
                    nxt = ('z',h+1,k) if h < H else ('zd',k)
                    row([(('dp',h,k),1),(nxt,-1)], 0, INF)
                if h <= b - 2 and h != t2:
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
                        # 前の区間（または区間の始まり）で h−2 以上に来ていれば、この区間の h の下りは D₂ でない
                        if any(lev[j] <= h - 2 for j in range(k + 1)) or (pre_f and fb <= h - 2): row([(('D2k',h,k),1)], 0, 0)
                        for j in range(k):
                            row([(('D2k',h,k),1),(('z',h-2,j),1)], -INF, 1)
                        # 同じ区間で h−2 に来て、区間が h より下で終わるなら、その後に D₂ でない h の下りがある
                        if lev[k+1] > h:
                            row([(('m',h,k),1),(('D2k',h,k),-1),(('z',h-2,k),-1)], 0, INF)
            if h in implied and h != t2 and h + 2 != t2 and h + 2 <= H and (h + 2) in CNT:
                # 補題 D: T より前の L_h の D2（Type I）は L_{h+2} の単位を生む。その下りは最初の証人より前に落ちうるので、
                # 区間の外の単位 pu（恒等式には入らず、目的関数にだけ入る）を許す（2026-12-07 agy の指摘で修正）
                coef = [(('m',h+2,k),1) for k in range(r)] + [(('D2',h+2),-1), (('D2',h),-1), (('pu',h+2),1)]
                row(coef, 0, INF)
        if outj is not None:
            up = outj - 1   # L_{outj−1} に一度来た後の L_{outj} の下りは窓の外
            for k in range(r):
                row([(('o',k),1),(('m',outj,k),-1)], -INF, 0)
                if any(lev[j] <= up for j in range(k + 1)) or pre_f:
                    row([(('o',k),1),(('m',outj,k),-1)], 0, INF)
                else:
                    for j in range(k):
                        if up >= Hmin: row([(('o',k),1),(('m',outj,k),-1),(('z',up,j),-M)], -M, INF)
                    if up >= Hmin and lev[k+1] > outj:
                        row([(('o',k),1),(('z',up,k),-1)], 0, INF)
        if fb is not None:
            if fpos is not None:
                for k in range(fpos):
                    for h in HS:
                        if h <= fb: row([(('z',h,k),1)], 0, 0)
            # 窓の中の L_{outj} の下り ≤ m_in = A₋ − 1 = Eq + 3
            row([(('Eq',),1)] + [(('o',k),1) for k in range(r)] + [(('m',outj,k),-1) for k in range(r)], -3, INF)
            # Type II の D₂ は次の一歩も下り（谷が L_{t2+2} に届く）。その下りも区間の中（谷は T より前に終わる）
            if t2 in HS:
                nxt = [(('m',t2+1,k),1) for k in range(r)] if t2 < H else [(('Nd',k),1) for k in range(r)]
                row([(('D2',t2),-1)] + nxt, 0, INF)
                if fresh:
                    # 区間ごと: D₂ の直後の下り（高さ L_{t2+1}）は同じ区間、ただしちょうどその時刻が次の要求なら次の区間
                    for k in range(r):
                        if t2 < H:
                            coef = [(('m',t2+1,k),1)] + ([(('m',t2+1,k+1),1)] if k + 1 < r and lev[k+1] == t2 + 1 else [])
                        else:
                            coef = [(('Nd',k),1)]
                        row([(('D2k',t2,k),-1)] + coef, 0, INF)
            if t2 in HS and fpos is not None:
                # (W) L_{t2} の D₂ が区間に無い（p0 より前）なら、窓 [σ, f−1) は [p0, f) を覆う。窓の中の L_{t2} 以下の下りは
                # Σ (2(h−t2)+1) = A₋ = Eq + 4 で、D₂ 自身（係数 1）は p0 より前なので、[p0, f) の分は Eq + 3 以下
                coef = []
                for k in range(fpos):
                    coef += [(('m',h,k), 2*(h-t2)+1) for h in HS if h >= t2] + [(('Ad',k),1),(('Nd',k),-2*t2)]
                coef += [(('Eq',),-1),(('D2',t2),-MA)]
                row(coef, -INF, 3)
                if fresh:
                    # D₂ が区間 k0 にあれば、k0 より後で f より前の区間は窓の中。V_q の D₂（1）と次の下り（3）は k0 の中
                    # （次の下りの時刻がちょうど要求なら k0+1 に入るので 1 だけ）。残りの面積は Eq（または Eq + 3）以下
                    for k0 in range(fpos):
                        coef = []
                        for k in range(k0 + 1, fpos):
                            coef += [(('m',h,k), 2*(h-t2)+1) for h in HS if h >= t2] + [(('Ad',k),1),(('Nd',k),-2*t2)]
                        if not coef: continue
                        extra = 3 if (k0 + 1 < r and lev[k0+1] == t2 + 1) else 0
                        coef += [(('Eq',),-1),(('D2k',t2,k0),MA)]
                        row(coef, -INF, extra + MA)
            if t2 in HS and fpos is not None:
                # (W2) 区間 k′ に窓の中の L_{outj} の下りがあれば σ はその区間の中かより前なので、k′ より後で f より前の区間は窓の中:
                # その L_{t2} 以下の下りの面積 ≤ A₋ = Eq + 4
                for kp in range(fpos):
                    row([(('m',outj,kp),1),(('o',kp),-1),(('yw',kp),-M)], -INF, 0)
                    coef = []
                    for k in range(kp + 1, fpos):
                        coef += [(('m',h,k), 2*(h-t2)+1) for h in HS if h >= t2] + [(('Ad',k),1),(('Nd',k),-2*t2)]
                    if not coef: continue
                    coef += [(('Eq',),-1),(('yw',kp),MA)]
                    row(coef, -INF, 4 + MA)
            if vq:
                # 谷の面積: 両端が L_{t2} 以上の区間で、L_{t2} の下りがちょうど一本でそれが D₂ なら、区間の L_{t2} より下は
                # d_q の谷 V_q ⊂ 窓 で、その面積 ≤ A₋ = Eq + 4
                for k in range(r):
                    if lev[k] <= t2 and lev[k+1] <= t2:
                        row([(('m',t2,k),1),(('bm',k),-2)], 0, INF)
                        coef = [(('m',h,k), 2*(h-t2)+1) for h in HS if h >= t2] + [(('Ad',k),1),(('Nd',k),-2*t2)]
                        coef += [(('Eq',),-1),(('D2k',t2,k),MA),(('bm',k),-MA)]
                        row(coef, -INF, 4 + MA)
            if fpos is not None:
                for i in range(fpos):
                    if R[i][0] != outj: continue
                    coef = []
                    for k in range(i, fpos):
                        for h in HS: coef.append((('m',h,k), 2*(h-outj)+1))
                        coef.append((('Ad',k),1)); coef.append((('Nd',k),-2*outj)); coef.append((('o',k),-MA))
                    coef.append((('Eq',),-MA))
                    row(coef, -INF, 11)
        c = np.zeros(n)
        for k in range(r):
            for h in HS:
                if h in CNT: c[idx[('m',h,k)]] += 1
            if outj is not None: c[idx[('o',k)]] += 1
        for h in HS:
            if h in CNT: c[idx[('D2',h)]] -= 1
            c[idx[('pu',h)]] += 1   # 区間の外の補題 D の単位（使うのは CNT の高さだけ）
        if fb is not None: c[idx[('Eq',)]] += 1
        lb = np.zeros(n); ub = np.full(n, np.inf)
        for name, i in idx.items():
            if name[0] in ('z','dp','zd','D2','D2k','bm','yw'): ub[i] = 1
        res = milp(c, constraints=LinearConstraint(np.array(A), lo, hi), integrality=np.ones(n), bounds=Bounds(lb, ub))
        if res.status != 0:
            continue
        val = round(res.fun)
        if best is None or val < best:
            best = val; bestord = R
            if verbose:
                x = res.x
                print('  並び', R, '最小', val, ' m:', [[int(round(x[idx[('m',h,k)]])) for h in HS] + [int(round(x[idx[('Nd',k)]]))] for k in range(r)])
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
