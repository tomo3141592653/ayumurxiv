"""証明の中間の主張を、焼きなましで集めた語で確かめる。
 K : e = f_{x+1}、v（高さ x−1）と s（高さ x−2）が e より前にあって Σ_{[v,e)}(u−(x−1)) = −4−S, Σ_{[s,e)}(u−(x−2)) = −6−S−l（S,l ≥ 0）、
     x の下り d に上りが続きその上りに証人がある（d は e の前か e+1）⇒ Σ_{x−5}^{x} c′_{<e} ≥ 4（d_x は x−1∉T_2 のとき数えない）。S=l=0 で x−1∉T_2 なら ≥ 5。
 J : s<v のとき、x−2, x−3 ∉ T_2 なら [s,v) の x−2..x−5 の D_2 でない下り（x−4∈T_2 なら x−3 は全部）≥ 3。
 II: x∈T_1, x+1∈T_2 ⇒ Σ_{x−5}^{x+2} c′ ≥ 6（y は要らない）。
 使い方: python check_K.py 語のファイル…（各行の最後の欄が語）"""
from common import *
def run(ws):
    st = Counter(); mn = {}
    for w in ws:
        v_, u, P, cn, kind, first, T1t, T2, c = full(w)
        dn = {}
        for i, ch in enumerate(v_):
            if ch == '-': dn.setdefault(u[i], []).append(i)
        cp = lambda h: c[h] - 2 * ((h - 1) in T2)
        for x in T1t:
            if x + 1 in T2:
                s = sum(cp(h) for h in range(x - 5, x + 3)); st['II'] += 1; mn['II'] = min(mn.get('II', 999), s)
                if s < 6: print('II 破れ', x, w)
        for x in range(min(u), max(u)):
            e = first.get(x + 1)
            if e is None or e == 0 or x < 1: continue
            ds = [d for d in dn.get(x, []) if (d < e or d == e + 1) and v_[d + 1] == '+' and cn[d] >= 1]
            if x in T1t and (T1t[x] < e or T1t[x] == e + 1): ds = [T1t[x]]
            if not ds: continue
            tv = [(t, (P[e] - P[t]) - (e - t) * (x - 1)) for t in range(e) if u[t] == x - 1]
            ts = [(t, (P[e] - P[t]) - (e - t) * (x - 2)) for t in range(e) if u[t] == x - 2]
            def cb(h):
                r = sum(unit(cn[d]) for d in dn.get(h, []) if d < e)
                return r - 2 * ((h - 1) in T2)
            base = sum(cb(h) for h in range(x - 5, x)); mx = sum(1 for d in dn.get(x, []) if d < e)
            for v, a in tv:
                S = -4 - a
                if S < 0: continue
                for s, b in ts:
                    l = -6 - S - b
                    if l < 0: continue
                    for d in ds:
                        if (x - 1) in T2:
                            mout = mx + 0; r = max(0, mx - 3 if d < e else mx - 3); need = 4
                        else: r = mx - (d < e); need = 5 if S == l == 0 else 4
                        val = base + r; k = ('K', S == l == 0, (x - 1) in T2)
                        st[k] += 1; mn[k] = min(mn.get(k, 999), val)
                        if val < need: print('K 破れ', k, val, x, w)
                    if s < v and not {x - 2, x - 3} & T2:
                        L = e - v; ar = sum(max(0, x - 2 - u[i]) for i in range(s, v))
                        n = 0
                        for h in range(x - 5, x - 1):
                            for q in dn.get(h, []):
                                if s <= q < v and (cn[q] < 2 or (h == x - 3 and x - 4 in T2)): n += 1
                        st['J'] += 1; mn['J'] = min(mn.get('J', 999), n); mn['J面積の余り'] = min(mn.get('J面積の余り', 999), ar - (L + l + 2))
                        if n < 3 or ar < L + l + 2: print('J 破れ', n, ar, L, l, x, w)
                    if v < s:
                        st['v<s'] += 1; mn['v<s m(x)'] = min(mn.get('v<s m(x)', 999), mx)
                        if mx < 10: print('v<s 破れ', mx, w)
    return st, mn
if __name__ == '__main__':
    ws = set()
    for f in sys.argv[1:]:
        for l in open(f):
            p = l.split()
            if p and re.fullmatch(r'[+\-]{12,}', p[-1]): ws.add(p[-1])
    st, mn = run(ws); print('語', len(ws))
    for k in st: print(k, '件数', st[k])
    for k in mn: print(k, '最小', mn[k])
