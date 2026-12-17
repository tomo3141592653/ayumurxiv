"""§6.3 の細い枝を狙う焼きなまし。枝の条件が全部そろい、しかも主張が破れる語に近いほど点が低い（0 なら反例）。
枝: x6 — q = x−6, c′(x−5) = 0, V（深さ2）に x−3 からの D_2 の小谷、e_0 が A で払われる（主張: 起きない）
    x5 — q = x−5, k = 1, e_0 が A, 証人 w < f_{x−3}, c′(x−4) = 0, f が B（主張: Σ_{[f_{x−2},e_0)} ≥ 5）
    x5b — x5 の条件のうち最後の主張以外がそろう語を集める（主張の破れは数えない）
使い方: uv run python code/anneal_S_branch.py x6 <seed> <反復> [種のファイル]"""
import sys, random, math, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fast_inspect import analyse
from collections import Counter
from anneal_S_typeII import mutate

def unit(k): return 4 if k == 0 else (1 if k == 1 else 0)

def score(w, br):
    u, P, cn, kind, first, T1t, T2 = analyse(w); n = len(w)
    c = Counter()
    for i in range(n):
        if w[i] == '-': c[u[i]] += unit(cn[i])
    cp = lambda h: c[h] - 2 * ((h - 1) in T2)
    S = lambda a, b, L: P[b] - P[a] - (b - a) * L
    best = 60
    qd = 6 if br == 'x6' else 5
    for x, d in T1t.items():
        if {x - q for q in T2 if x - 6 <= q <= x - 2} != {qd}: continue
        t = d + 1; h = x - 2
        s = next(s for s in range(t) if u[s] == h and S(s, t, h) == -1)
        exc = []; i = s
        while i <= d:
            if u[i] < h:
                j = i
                while u[j] < h: j += 1
                exc.append((i - 1, j, h - min(u[i:j]))); i = j
            else: i += 1
        sc = 10
        two = [e for e in exc if e[2] == 2]
        if not two:
            best = min(best, sc + 5 + max(e[2] for e in exc)); continue
        e0, ret, _ = two[0]
        dips = [i for i in range(e0 + 1, ret) if w[i] == '-' and u[i] == x - 3]
        r = ret - 1
        if br == 'x6':
            sc = 3 * max(0, cp(x - 5)) + (0 if any(cn[f] >= 2 for f in dips) else 3) + (0 if 'A' in kind[e0] else 3)
        else:
            k = len(dips); f = dips[0]
            wit = [v for v in range(e0) if u[v] == x - 4 and S(v, r, x - 4) == -1]
            sc = 2 * abs(k - 1) + (0 if 'A' in kind[e0] else 3) + (0 if wit and min(wit) < first[x - 3] else 2) \
                 + 3 * max(0, cp(x - 4)) + (0 if 'B' in kind[f] else 3)
            if br == 'x5' and sc == 0:
                sc = max(0, S(first[x - 2], e0, x - 4) - 4)
        best = min(best, sc)
    return best

if __name__ == "__main__":
    br = sys.argv[1]; random.seed(int(sys.argv[2])); N = int(sys.argv[3])
    seeds = []
    if len(sys.argv) > 4:
        for mm in re.finditer(r'[+\-]{20,}', open(sys.argv[4]).read()):
            v = mm.group(0)
            if len(v) <= 260 and score(v, br) < 60: seeds.append(v)
    w = random.choice(seeds) if seeds else ''.join(random.choice('++-') for _ in range(120))
    s = score(w, br); T = 2.0; got = {}
    for it in range(N):
        v = mutate(w)
        if len(v) > 260: continue
        sv = score(v, br)
        if sv <= s or random.random() < math.exp((s - sv) / T):
            w, s = v, sv
            L = got.setdefault(s, [])
            if w not in L and len(L) < 5: L.append(w)
        T = max(0.25, 2.0 * (1 - it / N))
    for k in sorted(got)[:3]:
        for v in got[k]: print(f"# {br} score={k}\n{v}")
