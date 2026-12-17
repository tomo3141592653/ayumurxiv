"""draft §6.3 Proposition 6.2 の検算: T_2 ∩ [x−6, x−2] = {q} の送り手 x で Σ_{x−5}^{x−1} c′ ≥ 3 と、各場合の途中の主張。
- q = x−6: c′(x−5) = 0 で V の x−3 からの小谷が D_2 なら、e_0 は A で払われない
- q = x−5: 最後の場合（k=1, e_0 が A, w < f_{x−3}, c′(x−4) = 0, f が B）で Σ_{[f_{x−2}, e_0)} (u−(x−4)) ≥ 5、
           かつ [f_{x−2}, e_0) に D_2 でない x−2 からの下りがある
- q = x−3: Fact 1（c′(x−2) ≤ 2 ⇒ c(x−5) ≥ 1）、Fact 2、Fact 3
- q = x−2: Fact 1、Fact 2（谷が最小の形なら c(x−4) ≥ 1）
使い方: uv run python code/check_S_typeII.py [語のファイル…]（無ければ code/*.txt と *.txt の語）"""
import sys, re, glob, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fast_inspect import analyse
from collections import Counter

def unit(k): return 4 if k == 0 else (1 if k == 1 else 0)

def check(w, st):
    u, P, cn, kind, first, T1t, T2 = analyse(w); n = len(w)
    c = Counter(); m = Counter(); downs = {}
    for i in range(n):
        if w[i] == '-':
            c[u[i]] += unit(cn[i]); m[u[i]] += 1; downs.setdefault(u[i], []).append(i)
    d2 = {u[i]: i for i in range(n) if w[i] == '-' and cn[i] >= 2}
    cp = lambda h: c[h] - 2 * ((h - 1) in T2)
    S = lambda a, b, L: P[b] - P[a] - (b - a) * L          # Σ_{[a,b)} (u − L)
    def fail(tag, x): st['FAIL_' + tag] += 1; print('FAIL', tag, x, w)
    def win(q):
        if q + 2 not in first: return None
        tau = first[q + 2] - 1
        for s in range(tau):
            if u[s] == q and S(s, tau, q) == -1: return s, tau
    def Aminus(q):
        ws = win(q); return sum(max(0, q - u[i]) for i in range(*ws)) if ws else None
    def mout(q):
        ws = win(q)
        return sum(1 for t in downs.get(q + 1, []) if not (ws and ws[0] <= t < ws[1]))
    for x, d in T1t.items():
        Q = {q for q in T2 if x - 6 <= q <= x - 2}
        if len(Q) >= 2:   # 複数の Type II: 和だけ確かめる（§6.3 の終わり）
            tagm = 'Q=' + ','.join(str(x - q) for q in sorted(Q, reverse=True))
            tot = sum(cp(h) for h in range(x - 5, x)); st[tagm] += 1
            st[f'min_{tagm}'] = min(st.get(f'min_{tagm}', 99), tot)
            if tot < 3: fail('sum_' + tagm, x)
            if x - 3 in Q and x - 4 not in Q and cp(x - 2) <= 2:   # Prop 6.3 (iii) の最初の主張
                st['multi x-3 c(x-4)'] += 1
                if c[x - 4] < 1: fail('m3_c4', x)
        if len(Q) != 1: continue
        q = next(iter(Q)); tag = f'x-{x - q}'
        tot = sum(cp(h) for h in range(x - 5, x)); st[tag] += 1
        if tot < 3: fail('sum_' + tag, x)
        st[f'min_{tag}'] = min(st.get(f'min_{tag}', 99), tot)
        if x - 1 in T2: st[f'min_{tag}+x-1'] = min(st.get(f'min_{tag}+x-1', 99), tot)
        t = d + 1; h = x - 2
        s = next(s for s in range(t) if u[s] == h and S(s, t, h) == -1)
        exc = []; i = s
        while i <= d:
            if u[i] < h:
                j = i
                while u[j] < h: j += 1
                exc.append((i - 1, j, h - min(u[i:j]))); i = j
            else: i += 1
        depth = max(e[2] for e in exc)
        if depth == 2:
            e0, ret, _ = next(e for e in exc if e[2] == 2)
            dips = [i for i in range(e0 + 1, ret) if w[i] == '-' and u[i] == x - 3]
            k = len(dips); r = ret - 1     # 戻りの上り（x−3 → x−2）
            if q == x - 6 and cp(x - 5) == 0 and any(cn[f] >= 2 for f in dips):
                st['x-6 key'] += 1
                if 'A' in kind[e0]: fail('x6_e0A', x)
            if q == x - 5 and k == 1 and 'A' in kind[e0]:
                wit = [v for v in range(e0) if u[v] == x - 4 and S(v, r, x - 4) == -1]
                f = dips[0]
                if wit and min(wit) < first[x - 3] and cp(x - 4) == 0 and 'B' in kind[f]:
                    st['x-5 key'] += 1
                    if S(first[x - 2], e0, x - 4) < 5: fail('x5_S', x)
                    if not any(cn[t2] < 2 for t2 in downs[x - 2] if first[x - 2] <= t2 < e0): fail('x5_unit', x)
        if q == x - 3:
            A = Aminus(q)
            if cp(x - 2) <= 2:
                st['x-3 F1'] += 1
                if c[x - 5] < 1: fail('x3_F1', x)
                if d2.get(x - 2) is not None and c[x - 4] < 1: fail('x3_F2', x)
                if A == 4 and mout(q) == 0:
                    st['x-3 F3'] += 1
                    g = d2[q] + 1
                    if c[x - 4] < 1 or cn[g] >= 2: fail('x3_F3', x)
        if q == x - 2:
            A = Aminus(q); dq = d2[q]
            shape = [u[i] - q for i in range(dq, dq + 5)] == [0, -1, -2, -1, 0]
            if A is not None and A <= 5 and (x - 1) in d2:
                st['x-2 F1'] += 1
                if c[x - 3] < 1: fail('x2_F1', x)
            if shape:
                st['x-2 F2'] += 1
                if c[x - 4] < 1: fail('x2_F2', x)
                if A == 4 and mout(q) == 0:
                    st['x-2 F2+'] += 1
                    if not (c[x - 4] + c[x - 5] >= 2 or (c[x - 4] >= 1 and c[x - 2] >= 1)): fail('x2_F2+', x)

if __name__ == "__main__":
    files = sys.argv[1:] or (glob.glob('*.txt') + glob.glob('code/*.txt'))
    st = Counter(); seen = set()
    for f in files:
        for mm in re.finditer(r'[+\-]{20,}', open(f, encoding='utf-8', errors='ignore').read()):
            v = mm.group(0)
            if v not in seen: seen.add(v); check(v, st)
    print(len(seen), 'words'); print(dict(sorted(st.items())))
