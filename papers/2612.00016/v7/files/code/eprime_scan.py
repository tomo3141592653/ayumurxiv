"""語の束から、連続3高さ x,x+1,x+2 の D2 下りがすべて Type I で τ0<d1 の場面を全部拾い、
E′ の場合分け（I: t1=a、IIa: d1=a、IIb: d1>a）と Case B（s2<d1）かどうか、t1 の証人の有無を表にする。
使い方: python3 code/eprime_scan.py <語を含むファイル...>"""
import re, sys
sys.path.insert(0, 'code')
from eprime_anatomy import walk, charges

def scan(w):
    u = walk(w); got, info, P = charges(w, u)
    f = {}
    for t, h in enumerate(u): f.setdefault(h, t)
    d2 = {u[d]: d for d, cs in got.items() if len(cs) == 2}
    out = []
    for x in sorted(d2):
        if not all(x + k in d2 for k in range(3)): continue
        d = [d2[x + k] for k in range(3)]
        if not all(w[dd + 1] == '+' for dd in d): continue   # Type I
        if x + 4 not in f: continue
        tau = [f[x + k + 2] - 1 for k in range(3)]
        if not tau[0] < d[1]: continue
        e = tau[0] + 1; a = e + 1
        t1 = next((t for t in range(e + 1, len(w)) if w[t] == '+' and u[t] == x + 1), None)
        case = 'I' if t1 == a else ('IIa' if d[1] == a else 'IIb')
        s2 = info[d[2] + 1][2]
        S = lambda s, b, lev: (P[b] - P[s]) - (b - s) * lev
        wit = [s for s in range(t1) if u[s] == x and S(s, t1, x) == -1]
        out.append(dict(x=x, case=case, caseB=s2 < d[1], s2=s2, e=e, t1=t1, d=d, tau=tau,
                        sig=[info[tt][2] for tt in tau], s=[info[dd + 1][2] for dd in d],
                        witness=wit[:3], echg=got.get(e)))
    return out

seen = set()
for fn in sys.argv[1:]:
    for line in open(fn, errors='ignore'):
        for w in re.findall(r'[+-]{40,}', line):
            if w in seen: continue
            seen.add(w)
            for r in scan(w):
                print(fn.split('/')[-1], len(w), r)
