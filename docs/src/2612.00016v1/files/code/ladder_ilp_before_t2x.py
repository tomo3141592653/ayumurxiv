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

def solve(reqs, zero=(), H=5, M=200, verbose=False, lastmin=None, implied=(), totmin=None, Hmin=1, count=None, fresh=False, t2=None, outj=None):
    # outj: この高さの下りは「q = L_{outj+1} の B 窓の外と分かるもの」だけ数える（Lemma TII。窓は f_{L_{outj−1}} より前で終わる）
    # t2: その高さ L_{t2} が Type II（深い入口が D₂ になりうる、補題 D はそこで使わない）
    # fresh: Lemma F′（h−2 に一度来た後の h の下りは B を受けない＝D₂ にならない）を区間ごとに入れる
    # Hmin < 1: T より前に L₁ より上（L₀ = x, L₋₁ = x+1）へ出てよい。恒等式 (E) はそのまま成り立つ（乱択で確認）。
    # count: 単位に数える高さ（既定 1..H）
    HS = list(range(Hmin, H+1)); CNT = set(count) if count is not None else set(range(1, H+1))
    best = None; bestord = None
    for order in itertools.permutations(range(len(reqs))):
        R = [reqs[i] for i in order]
        r = len(R)
        lev = [q[0] for q in R] + [1]          # 区間 k の端: lev[k] → lev[k+1]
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
        n = len(idx)
        A = []; lo = []; hi = []
        def row(coef, l, u):
            a = np.zeros(n)
            for name, c in coef: a[idx[name]] += c
            A.append(a); lo.append(l); hi.append(u)
        INF = np.inf
        # (E)
        for i, q in enumerate(R):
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
                        if any(lev[j] <= h - 2 for j in range(k + 1)): row([(('D2k',h,k),1)], 0, 0)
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
                if any(lev[j] <= up for j in range(k + 1)):
                    row([(('o',k),1),(('m',outj,k),-1)], 0, INF)
                else:
                    for j in range(k):
                        if up >= Hmin: row([(('o',k),1),(('m',outj,k),-1),(('z',up,j),-M)], -M, INF)
                    if up >= Hmin and lev[k+1] > outj:
                        row([(('o',k),1),(('z',up,k),-1)], 0, INF)
        c = np.zeros(n)
        for k in range(r):
            for h in HS:
                if h in CNT: c[idx[('m',h,k)]] += 1
            if outj is not None: c[idx[('o',k)]] += 1
        for h in HS:
            if h in CNT: c[idx[('D2',h)]] -= 1
            c[idx[('pu',h)]] += 1   # 区間の外の補題 D の単位（使うのは CNT の高さだけ）
        lb = np.zeros(n); ub = np.full(n, np.inf)
        for name, i in idx.items():
            if name[0] in ('z','dp','zd','D2','D2k'): ub[i] = 1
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
