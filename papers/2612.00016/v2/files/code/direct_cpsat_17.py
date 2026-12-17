"""17形を語そのものを変数にした CP-SAT で調べる（12/15、agy の「合計 ≤16 の実行可能解を W ごと探せ」）。

語の各時刻の上り下りを二値にし、fast_inspect.analyse の払い（窓の証人、A = 最後の q+1 の下り、
B = 最初の証人以後の最初の q−1 の下り）と、insert_valley_22.score の Case B の判定・帯の単位
（帯 [x−5, x+1] の下りごとに cnt=0 なら 4、1 なら 1）を、全部「同値」の行で書く（片側の緩和は使わない）。
だから語を固定すれば補助変数は一つに決まり、score と同じ値になる（照合 1 で確かめる）。

払いの行は、払い先の高さが関係する上りだけに置く（rel=(qlo,qhi)）。帯 [x−5,x+1] と T₁ の x+2 の
下りを払えるのは高さ q ∈ [x−6, x+3] の上りだけ（A は q+1、B は q−1 を払う）なので、それ以外の上りの
払いは帯の単位と Case B の判定に効かない。

語の形: 時刻 < vars_from は定数（cnt はその部分の上りの払いを analyse で数えた定数 + 後の上りの払い）、
それ以後は二値（fix で値を決めてもよい）、最後に '+' を PAD 個（insert_valley_22 と同じ 20）。

使い方（recaman/ で）:
  python code/direct_cpsat_17.py check1 [本数]      照合 1: 乱択の語を固定して score と一致するか
  python code/direct_cpsat_17.py check2              照合 2: 小さい自由区間の全数え上げの最小と CP-SAT の最小
  python code/direct_cpsat_17.py run F UB [秒] [L]   17形（L は最後の下りの時刻）。: 頭 [0,294) を 17 の語に固定、[294,294+F) を自由、合計 ≤UB を探す
"""
import os, sys, time, itertools, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fast_inspect import analyse
from ortools.sat.python import cp_model

PAD = 20
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)


def lin(terms, c0=0):
    """Σ coef·項 + c0。項が全部定数なら int、そうでなければ CP-SAT の線形式。"""
    vs, cs = [], []
    for v, k in terms:
        if isinstance(v, (int, bool)):
            c0 += k * int(v)
        elif k:
            vs.append(v); cs.append(k)
    if not vs:
        return c0
    return cp_model.LinearExpr.WeightedSum(vs, cs) + c0


def unit(c):
    return 4 if c == 0 else (1 if c == 1 else 0)


def score(v, x):
    """insert_valley_22.score と同じ数え方（x を引数に、合計だけ返す）。Case B でなければ None。"""
    w = v + '+' * PAD
    u, P, cnt, kind, first, T1t, T2 = analyse(w)
    if not all(h in T1t for h in (x, x + 1, x + 2)):
        return None
    d1, d2 = T1t[x + 1], T1t[x + 2]
    tau0 = first[x + 2] - 1
    T1 = max(d1, tau0); t = d2 + 1
    s2 = next((s for s in range(t) if u[s] == x and P[t] - P[s] - (t - s) * x == -1), None)
    if s2 is None or not s2 < T1:
        return None
    return sum(unit(cnt[i]) for i in range(len(w)) if w[i] == '-' and x - 5 <= u[i] <= x + 1)


class Model:
    """語 v（長さ n、PAD 込みで N = n + PAD）を CP-SAT にする。
    head: 時刻 < vars_from の文字列（定数）。fix: {時刻: '+' / '-'}（vars_from 以後を固定する）。"""

    def __init__(self, head, n, x, rel=None, fix=None, ub=None, need_caseB=True):
        self.md = md = cp_model.CpModel()
        self.x = x
        self.n = n; N = self.N = n + PAD
        vf = self.vf = len(head)
        self.TRUE = md.NewConstant(1); self.FALSE = md.NewConstant(0)
        qlo, qhi = rel if rel else (-10**6, 10**6)
        # 文字
        self.bit = []
        for i in range(N):
            if i < vf:
                self.bit.append(head[i] == '+')
            elif i >= n:
                self.bit.append(True)
            else:
                b = md.NewBoolVar(f'b{i}')
                if fix and i in fix:
                    md.Add(b == (1 if fix[i] == '+' else 0))
                self.bit.append(b)
        # 高さ u[0..N] と P[0..N]（P[i+1] = P[i] + u[i]）。定数か IntVar、範囲も持つ
        u = [0]; ulo = [0]; uhi = [0]
        P = [0]; Plo = [0]; Phi = [0]
        for i in range(N):
            b = self.bit[i]
            if isinstance(b, bool) and isinstance(u[i], int):
                nu = u[i] + (1 if b else -1); u.append(nu); ulo.append(nu); uhi.append(nu)
            else:
                lo = ulo[i] + (1 if b is True else -1); hi = uhi[i] + (-1 if b is False else 1)
                v = md.NewIntVar(lo, hi, f'u{i+1}')
                bb = (1 if b else 0) if isinstance(b, bool) else b
                md.Add(v == lin([(u[i], 1), (bb, 2)], -1))
                u.append(v); ulo.append(lo); uhi.append(hi)
            if isinstance(u[i], int) and isinstance(P[i], int):
                P.append(P[i] + u[i]); Plo.append(P[-1]); Phi.append(P[-1])
            else:
                lo = Plo[i] + ulo[i]; hi = Phi[i] + uhi[i]
                v = md.NewIntVar(lo, hi, f'P{i+1}'); md.Add(v == lin([(P[i], 1), (u[i], 1)]))
                P.append(v); Plo.append(lo); Phi.append(hi)
        self.u, self.ulo, self.uhi, self.P = u, ulo, uhi, P
        self._eqc = {}

        # 頭の上りの払い（定数）
        hu, hP, hcnt, *_ = analyse(head) if vf else (None, None, [], None)
        self.hcnt = list(hcnt) + [0] * (N - vf)

        def up(i):
            return self.lit(self.bit[i])

        def dn(i):
            return self.neg(self.lit(self.bit[i]))

        # 払いの行
        pay = {}   # d → [払いの二値]
        self.wit = {}   # (t, s) → 証人の二値
        for t in range(max(vf, 0), N):
            if self.bit[t] is False:
                continue
            if uhi[t] < qlo or ulo[t] > qhi:
                continue
            relq = self.AND([up(t), self.ge(u[t], qlo, ulo[t], uhi[t]), self.le(u[t], qhi, ulo[t], uhi[t])])
            if relq is self.FALSE:
                continue
            # 証人 s < t: u_s = u_t − 1, P_t − P_s − (t−s)(u_t − 1) = −1
            W = {}
            for s in range(t):
                if uhi[s] < ulo[t] - 1 or ulo[s] > uhi[t] - 1 or uhi[s] < qlo - 1 or ulo[s] > qhi - 1:
                    continue
                h_eq = self.heq(s, t, -1)
                if h_eq is self.FALSE:
                    continue
                # u_s = u_t − 1 のもとで、窓の和 + 1 = P_t − P_s − (t−s)·u_s + 1
                expr = lin([(P[t], 1), (P[s], -1), (u[s], -(t - s))], 1)
                d_eq = self.eq0(expr, ('win', s, t))
                lit = self.AND([relq, h_eq, d_eq])
                if lit is not self.FALSE:
                    W[s] = lit; self.wit[(t, s)] = lit
            wit = self.OR(list(W.values()))
            if wit is self.FALSE:
                continue
            # A: 最後の、高さ u_t + 1 の下り
            candA = []
            for a in range(t):
                if self.bit[a] is True or uhi[a] < ulo[t] + 1 or ulo[a] > uhi[t] + 1 or uhi[a] < qlo + 1 or ulo[a] > qhi + 1:
                    continue
                m = self.AND([dn(a), self.heq(a, t, +1)])
                if m is not self.FALSE:
                    candA.append((a, m))
            SA = self.FALSE; suff = {}
            for a, m in reversed(candA):
                suff[a] = SA                       # a より後に候補があるか
                SA = self.OR([SA, m])
            hasA = SA
            for a, m in candA:
                pay.setdefault(a, []).append(self.AND([wit, m, self.neg(suff[a])]))
            # B: 最初の証人以後の最初の、高さ u_t − 1 の下り
            candB = []
            for b in range(t):
                if self.bit[b] is True or uhi[b] < ulo[t] - 1 or ulo[b] > uhi[t] - 1 or uhi[b] < qlo - 1 or ulo[b] > qhi - 1:
                    continue
                m = self.AND([dn(b), self.heq(b, t, -1)])
                if m is not self.FALSE:
                    candB.append((b, m))
            if candB:
                notA = self.neg(hasA)
                Ws = sorted(W.items())
                E = self.FALSE; k = 0; G = self.FALSE
                for b, m in candB:
                    while k < len(Ws) and Ws[k][0] <= b:
                        E = self.OR([E, Ws[k][1]]); k += 1
                    cand = self.AND([m, E])
                    pay.setdefault(b, []).append(self.AND([notA, cand, self.neg(G)]))
                    G = self.OR([G, cand])
        self.pay = pay

        # cnt と単位（帯の下りと T₁ の高さの下りだけ）
        lo_h, hi_h = x - 5, x + 2
        self.cnt = {}; obj = []; self.unitlits = {}
        ge2 = {}
        for d in range(N):
            if self.bit[d] is True or uhi[d] < lo_h or ulo[d] > hi_h:
                continue
            ps = [p for p in pay.get(d, []) if p is not self.FALSE]
            c0 = self.hcnt[d] if d < vf else 0
            c = md.NewIntVar(c0, c0 + len(ps), f'cnt{d}')
            md.Add(c == lin([(self.iv(p), 1) for p in ps], c0))
            self.cnt[d] = c
            z0 = md.NewBoolVar(''); z1 = md.NewBoolVar(''); g2 = md.NewBoolVar('')
            md.Add(c == 0).OnlyEnforceIf(z0); md.Add(c != 0).OnlyEnforceIf(z0.Not())
            md.Add(c == 1).OnlyEnforceIf(z1); md.Add(c != 1).OnlyEnforceIf(z1.Not())
            md.Add(c >= 2).OnlyEnforceIf(g2); md.Add(c <= 1).OnlyEnforceIf(g2.Not())
            ge2[d] = g2
            inb = self.AND([dn(d), self.ge(u[d], x - 5, ulo[d], uhi[d]), self.le(u[d], x + 1, ulo[d], uhi[d])])
            if inb is not self.FALSE:
                o4 = self.AND([inb, z0]); o1 = self.AND([inb, z1])
                self.unitlits[d] = (o4, o1)
                obj += [(self.iv(o4), 4), (self.iv(o1), 1)]
        self.obj = lin(obj, 0)

        # T₁: 高さ h の下り d で cnt ≥ 2、次が上り。高さ h の最後のもの
        def t1lits(h):
            L = []
            for d in sorted(ge2):
                if d + 1 >= N or self.bit[d + 1] is False or ulo[d] > h or uhi[d] < h:
                    continue
                L.append((d, self.AND([dn(d), ge2[d], up(d + 1), self.heq_c(d, h)])))
            L = [(d, l) for d, l in L if l is not self.FALSE]
            last = []; S = self.FALSE
            for d, l in reversed(L):
                last.append((d, self.AND([l, self.neg(S)]))); S = self.OR([S, l])
            return L, last[::-1], S
        self.inT1 = {}
        T1last = {}
        for h in (x, x + 1, x + 2):
            L, last, S = t1lits(h)
            self.inT1[h] = S; T1last[h] = last
        # R'_i: max_{k ≤ i} u_k ≤ x+1
        Rp = []; cur = self.TRUE
        for i in range(N + 1):
            cur = self.AND([cur, self.le(u[i], x + 1, ulo[i], uhi[i])]); Rp.append(cur)
        # Case B: d₂ = 最後の T₁ 下り（高さ x+2）、t = d₂+1 の証人 s が s < d₁ か s+1 < f_{x+2}
        after = {}
        L1 = T1last[x + 1]
        cb = []
        for d2, l2 in T1last[x + 2]:
            t = d2 + 1
            for s in range(t):
                wl = self.wit.get((t, s))
                if wl is None or wl is self.FALSE:
                    continue
                aft = self.OR([l for d1, l in L1 if d1 > s])
                cb.append(self.AND([l2, wl, self.OR([aft, Rp[s + 1]])]))
        self.caseB = self.AND([self.inT1[x], self.inT1[x + 1], self.inT1[x + 2], self.OR(cb)])
        if need_caseB:
            md.AddBoolOr([self.caseB])
        if ub is not None:
            md.Add(self.obj <= ub)

    # ---- 二値の道具（定数をたたむ）
    def lit(self, b):
        if b is True: return self.TRUE
        if b is False: return self.FALSE
        return b

    def neg(self, l):
        if l is self.TRUE: return self.FALSE
        if l is self.FALSE: return self.TRUE
        return l.Not()

    def iv(self, l):
        return 1 if l is self.TRUE else (0 if l is self.FALSE else l)

    def AND(self, ls):
        ls = [self.lit(l) for l in ls]
        if any(l is self.FALSE for l in ls): return self.FALSE
        ls = [l for l in ls if l is not self.TRUE]
        if not ls: return self.TRUE
        if len(ls) == 1: return ls[0]
        b = self.md.NewBoolVar('')
        self.md.AddBoolAnd(ls).OnlyEnforceIf(b)
        self.md.AddBoolOr([l.Not() for l in ls] + [b])
        return b

    def OR(self, ls):
        ls = [self.lit(l) for l in ls]
        if any(l is self.TRUE for l in ls): return self.TRUE
        ls = [l for l in ls if l is not self.FALSE]
        if not ls: return self.FALSE
        if len(ls) == 1: return ls[0]
        b = self.md.NewBoolVar('')
        self.md.AddBoolOr(ls).OnlyEnforceIf(b)
        for l in ls: self.md.AddImplication(l, b)
        return b

    def eq0(self, expr, key):
        """expr == 0 の二値（両向き）。"""
        if isinstance(expr, int):
            return self.TRUE if expr == 0 else self.FALSE
        b = self.md.NewBoolVar('')
        self.md.Add(expr == 0).OnlyEnforceIf(b); self.md.Add(expr != 0).OnlyEnforceIf(b.Not())
        return b

    def heq(self, a, t, delta):
        """u_a == u_t + delta"""
        key = (a, t, delta)
        if key in self._eqc: return self._eqc[key]
        ua, ut = self.u[a], self.u[t]
        if self.uhi[a] < self.ulo[t] + delta or self.ulo[a] > self.uhi[t] + delta:
            r = self.FALSE
        elif isinstance(ua, int):
            r = self.heq_c(t, ua - delta)
        elif isinstance(ut, int):
            r = self.heq_c(a, ut + delta)
        else:
            r = self.eq0(lin([(ua, 1), (ut, -1)], -delta), key)
        self._eqc[key] = r
        return r

    def heq_c(self, d, h):
        """u_d == h（同じ (d, h) は一つの二値を使い回す）"""
        if self.ulo[d] > h or self.uhi[d] < h: return self.FALSE
        key = ('c', d, h)
        if key not in self._eqc:
            self._eqc[key] = self.eq0(lin([(self.u[d], 1)], -h), key)
        return self._eqc[key]

    def ge(self, e, c, lo, hi):
        if lo >= c: return self.TRUE
        if hi < c: return self.FALSE
        b = self.md.NewBoolVar(''); self.md.Add(e >= c).OnlyEnforceIf(b); self.md.Add(e <= c - 1).OnlyEnforceIf(b.Not()); return b

    def le(self, e, c, lo, hi):
        if hi <= c: return self.TRUE
        if lo > c: return self.FALSE
        b = self.md.NewBoolVar(''); self.md.Add(e <= c).OnlyEnforceIf(b); self.md.Add(e >= c + 1).OnlyEnforceIf(b.Not()); return b

    def word(self, sv):
        return ''.join('+' if (b is True or (not isinstance(b, bool) and sv.Value(b))) else '-' for b in self.bit[:self.n])


def solve(m, secs=None, workers=8, minimize=True):
    sv = cp_model.CpSolver()
    if secs: sv.parameters.max_time_in_seconds = secs
    sv.parameters.num_workers = workers
    if minimize:
        m.md.Minimize(m.obj)
    st = sv.Solve(m.md)
    return st, sv


REL = lambda x: (x - 6, x + 3)


def check1(nwords=300, seed=1):
    """照合 1: 乱択の語を固定して、CP-SAT の Case B・合計が score と一致するか（全高さ・関係する高さの両方）。
    語は score が Case B を返す語を多めに混ぜる（17・22 の語の局所の変形）。"""
    random.seed(seed)
    W17 = open(os.path.join(ROOT, 'cB_word17s.txt')).read().strip()
    PRE22 = '--+-+-+----++++++--++-----++++++--++-+++'
    V22 = W17[:294] + PRE22 + W17[298:]
    bad = 0; nB = 0; done = 0
    t0 = time.time()
    cases = []
    for k in range(nwords):
        r = random.random()
        if r < 0.4:   # 小さい x の乱択の語
            n = random.randint(8, 40); x = random.randint(1, 4)
            w = ''.join(random.choice('+-') for _ in range(n))
            cases.append((w, x, 0, None))
        else:         # 17 / 22 の語の頭を固定し、後ろを少し変えた語（x=15）
            base = random.choice([W17, V22])
            v = list(base)
            for _ in range(random.randint(0, 4)):
                i = random.randrange(294, len(v) - 25); j = random.randrange(i, min(len(v) - 20, i + 12))
                seg = v[i:j]; random.shuffle(seg); v[i:j] = seg
            cases.append((''.join(v), 15, 294, REL(15)))
    for w, x, vf, rel in cases:
        ref = score(w, x)
        fix = {i: w[i] for i in range(vf, len(w))}
        m = Model(w[:vf], len(w), x, rel=rel, fix=fix, need_caseB=False)
        st, sv = solve(m, workers=1, minimize=False)
        if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
            print('  解けない', w, x, st); bad += 1; continue
        cb = bool(sv.Value(m.caseB)) if not isinstance(m.caseB, bool) else m.caseB
        val = sv.Value(m.obj) if not isinstance(m.obj, int) else m.obj
        ok = (ref is None and not cb) or (ref is not None and cb and val == ref)
        # Case B でない語も、帯の単位の合計は analyse の数えと一致するはず
        u, P, cnt, kind, first, T1t, T2 = analyse(w + '+' * PAD)
        raw = sum(unit(cnt[i]) for i in range(len(w) + PAD) if w[i:i+1] == '-' and x - 5 <= u[i] <= x + 1)
        ok = ok and val == raw
        # T₁ の三つの高さの所属
        for h in (x, x + 1, x + 2):
            lit = m.inT1[h]
            v = (lit is m.TRUE) or (lit is not m.FALSE and sv.Value(lit))
            ok = ok and (bool(v) == (h in T1t))
        nB += ref is not None; done += 1
        if not ok:
            bad += 1
            print('  不一致', w, x, 'score', ref, 'CP-SAT', cb, val, 'raw', raw)
    print(f'照合 1: {done} 語（Case B {nB}）、不一致 {bad}、{time.time() - t0:.1f} s', flush=True)
    return bad


def enum_min(head, F, tail, x):
    best = None; arg = None; nB = 0
    for bits in itertools.product('+-', repeat=F):
        v = head + ''.join(bits) + tail
        r = score(v, x)
        if r is not None:
            nB += 1
            if best is None or r < best: best, arg = r, v
    return best, arg, nB


def check2():
    """照合 2: 自由区間の全数え上げの最小と CP-SAT の最小（Case B を課す）。
    (a) 語全体が自由な小さい語（長さ ≤ 20、x = 1..3、全高さ）。
    (b) 17 / 22 の語の一部の区間（長さ 12〜16）を自由にし、前後は固定（x = 15、関係する高さだけ）。"""
    W17 = open(os.path.join(ROOT, 'cB_word17s.txt')).read().strip()
    PRE22 = '--+-+-+----++++++--++-----++++++--++-+++'
    V22 = W17[:294] + PRE22 + W17[298:]
    bad = 0
    tests = []
    for n in (14, 16, 18, 20):
        for x in (1, 2, 3):
            tests.append(('全部自由', '', n, '', x, None))
    for base, nm in ((W17, '17'), (V22, '22')):
        for a, F in ((294, 14), (298, 16), (305, 16), (311, 16), (320, 16), (330, 14)):
            if a + F > len(base) - 10: continue
            tests.append((f'{nm} の [{a},{a+F})', base[:a], F, base[a + F:], 15, REL(15)))
    for name, head, F, tail, x, rel in tests:
        t0 = time.time()
        ref, arg, nB = enum_min(head, F, tail, x)
        t1 = time.time()
        n = len(head) + F + len(tail)
        fix = {i: tail[i - len(head) - F] for i in range(len(head) + F, n)}
        m = Model(head, n, x, rel=rel, fix=fix)
        st, sv = solve(m, workers=8)
        if st == cp_model.OPTIMAL:
            got = sv.Value(m.obj); wd = m.word(sv); chk = score(wd, x)
        elif st == cp_model.INFEASIBLE:
            got = None; chk = None
        else:
            got = '?'; chk = None
        ok = (got == ref) and (got is None or chk == got)
        bad += not ok
        print(f'  {name:16s} x={x} 自由 {F:2d}: 数え上げ 最小 {ref}（Case B {nB} 語、{t1-t0:.0f}s）  CP-SAT {got}（解の語の score {chk}、{time.time()-t1:.1f}s）  {"一致" if ok else "不一致"}', flush=True)
    print(f'照合 2: {len(tests)} 件、不一致 {bad}')
    return bad


def check3(ns=(12, 16, 20), xs=(1, 2, 3)):
    """照合 3: 語全体が自由な小さい語（長さ ≤ 20 では Case B の語が無いので、照合 2 (a) は空の一致）。
    代わりに Case B を課さずに、帯の単位の合計の最小・最大と、「x, x+1 ∈ T₁」を課した最小・最大を、
    全数え上げ（analyse）と CP-SAT（全高さ / 関係する高さだけ）で比べる。"""
    bad = 0
    for n in ns:
        t0 = time.time()
        stats = {x: {} for x in xs}
        for bits in itertools.product('+-', repeat=n):
            v = ''.join(bits); w = v + '+' * PAD
            u, P, cnt, kind, first, T1t, T2 = analyse(w)
            for x in xs:
                val = sum(unit(cnt[i]) for i in range(n) if w[i] == '-' and x - 5 <= u[i] <= x + 1)
                keys = ['all'] + (['T1'] if (x in T1t and x + 1 in T1t) else [])
                for k in keys:
                    lo, hi = stats[x].get(k, (10**9, -1))
                    stats[x][k] = (min(lo, val), max(hi, val))
        te = time.time() - t0
        for x in xs:
            for rel in (None, REL(x)):
                for k in ('all', 'T1'):
                    ref = stats[x].get(k)
                    got = []
                    for sense in (1, -1):
                        m = Model('', n, x, rel=rel, need_caseB=False)
                        if k == 'T1':
                            m.md.AddBoolAnd([m.lit(m.inT1[x]), m.lit(m.inT1[x + 1])])
                        if isinstance(m.obj, int):
                            got.append(m.obj); continue
                        m.md.Minimize(sense * m.obj)
                        sv = cp_model.CpSolver(); sv.parameters.num_workers = 8
                        st = sv.Solve(m.md)
                        if st == cp_model.OPTIMAL:
                            wd = m.word(sv)
                            u, P, cnt, kind, first, T1t, T2 = analyse(wd + '+' * PAD)
                            chk = sum(unit(cnt[i]) for i in range(n) if wd[i] == '-' and x - 5 <= u[i] <= x + 1)
                            got.append(sv.Value(m.obj) if chk == sv.Value(m.obj) else ('解の語と食い違い', sv.Value(m.obj), chk))
                        else:
                            got.append(None if st == cp_model.INFEASIBLE else '?')
                    gotv = None if got[0] is None else tuple(got)
                    ok = (gotv == ref)
                    bad += not ok
                    print(f'  長さ {n} x={x} {"全高さ" if rel is None else "関係する高さ"} {k:3s}: 数え上げ (最小, 最大) {ref}  CP-SAT {gotv}  {"一致" if ok else "不一致"}', flush=True)
        print(f'  （長さ {n} の数え上げ {te:.0f}s）', flush=True)
    print(f'照合 3: 不一致 {bad}')
    return bad


def run17(F, UB, secs, head_len=294, base='17', hint=None, last=None):
    # 後ろの上りは高さ x+3=18 を必ず超える長さにする（u_294=10 なので終わりの高さは 10−F 以上）。
    # それより先の上りは帯の払いにも T₁ にも関係しないので、「以後は上りだけ」の語を尽くす
    global PAD
    PAD = max(20, F + 10)
    W17 = open(os.path.join(ROOT, 'cB_word17s.txt')).read().strip()
    head = W17[:head_len]
    n = head_len + F
    t0 = time.time()
    # last: 自由区間の最後の下りの時刻（以後は上り）。F まで実行不能なら、F+1 は last = head_len+F だけ調べればよい
    fix = None if last is None else {i: ('-' if i == last else '+') for i in range(last, n)}
    m = Model(head, n, 15, rel=REL(15), ub=UB, fix=fix)
    if hint:
        for i, c in enumerate(hint[head_len:n]):
            b = m.bit[head_len + i]
            if not isinstance(b, bool): m.md.AddHint(b, 1 if c == '+' else 0)
    tb = time.time() - t0
    sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = secs; sv.parameters.num_workers = int(os.environ.get('WORKERS', 10))
    st = sv.Solve(m.md)
    name = sv.StatusName(st)
    tag = '' if last is None else f'・最後の下り {last}'
    print(f'17形 頭 [0,{head_len}) 固定・自由 [{head_len},{n}){tag}・PAD {PAD}・合計 ≤{UB}: {name}  組立 {tb:.0f}s 解 {sv.WallTime():.0f}s'
          f'  （変数 {len(m.md.Proto().variables)}、行 {len(m.md.Proto().constraints)}）', flush=True)
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        wd = m.word(sv)
        r = score(wd, 15)
        print('  語', wd[head_len:], ' CP-SAT の合計', sv.Value(m.obj), ' score', r, flush=True)
        return name, wd, r
    return name, None, None


def run17min(F, secs, head_len=294):
    """17形の最小を時間内で: 見つかった最良の語と、証明された下界（BestObjectiveBound）。"""
    W17 = open(os.path.join(ROOT, 'cB_word17s.txt')).read().strip()
    m = Model(W17[:head_len], head_len + F, 15, rel=REL(15))
    m.md.Minimize(m.obj)
    sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = secs; sv.parameters.num_workers = int(os.environ.get('WORKERS', 10))
    st = sv.Solve(m.md)
    print(f'17形の最小 自由 [{head_len},{head_len+F}): {sv.StatusName(st)}  最良 {sv.ObjectiveValue() if st in (cp_model.OPTIMAL, cp_model.FEASIBLE) else None}'
          f'  下界 {sv.BestObjectiveBound()}  {sv.WallTime():.0f}s', flush=True)
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        wd = m.word(sv); print('  語', wd[head_len:], ' score', score(wd, 15), flush=True)


if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'check1':
        sys.exit(1 if check1(int(sys.argv[2]) if len(sys.argv) > 2 else 300) else 0)
    elif cmd == 'check3':
        sys.exit(1 if check3() else 0)
    elif cmd == 'check2':
        sys.exit(1 if check2() else 0)
    elif cmd == 'run':
        F, UB = int(sys.argv[2]), int(sys.argv[3]); secs = float(sys.argv[4]) if len(sys.argv) > 4 else 1200
        if UB < 0:   # 最小を求める（上限なし、時間内の最良と下界を出す）
            run17min(F, secs); sys.exit(0)
        last = int(sys.argv[5]) if len(sys.argv) > 5 else None
        name, wd, r = run17(F, UB, secs, last=last)
        if wd:
            out = os.path.join(HERE, f'direct_cpsat_17_F{F}_UB{UB}{"" if last is None else f"_L{last}"}.txt')
            open(out, 'w').write(f'{r}\t{wd}\n'); print('  保存', out)
