"""Certificate for order 7 (and a re-run of order 6): recheck.py of the paper plus Lemma B of proof.md.

For every class (k,T) and every subset phi of frames, find u in (0,1+s)^n and one of three lower bounds of
min_{T(r)} |P_L| such that   sum_j w_s(u_j) - (1/2) log(bound) + (n/2) log 2 < 0   (interval arithmetic):
  N  Lemma 4.2 of the paper (tangent plane), as in recheck.py
  S  Lemma 5.1 of the paper, as in recheck.py
  C  Lemma B of proof.md: f = prod_{Phi} z_k * ( C + sum_{j notin Phi} nu_j z_j - sum_{j in Phi} nu_j / z_j ),
     nu_j >= 0, so that P_L(y) = prod_Phi y_k^2 * ( C^2 + W^2 ),  W = sum nu_j y_j + sum_Phi nu_j / y_j.
The order of the attempts: N at u=(1,..,1); N at the point u read off from the table of Proposition A
(gtable.py); C if the lattice has that form; then the floating point searches of recheck.py.
The search is irrelevant for rigour; EN, ES, EC are evaluated exactly/with intervals at the point found.

usage: python recheck7.py classes.txt s eps gtable.json [--part i m] [--stop x] [--out file.tsv] [--hmax H] [--nosearch]
  --nosearch   only the cheap attempts (no floating point search); for a first pass
tsv columns: margin (upper end), H^2, k, class index, phi, type, 1000*u, A (1 if Proposition A applies to the case)
"""
import sys, math, itertools
from fractions import Fraction as Fr
import numpy as np
from mpmath import iv
import recheck as R
import gtable as G
from recheck import Chk, fpoly, flip, P_and_a, L, key, search

def sumform(c, n):
    "(Phi mask, C, nu list) with f = +-prod_Phi z (C + sum_{notin} nu z - sum_{in} nu/z), nu>=0; or None"
    sup = [S for S, x in enumerate(c) if x]
    m0 = sup[0]
    for Phi in [m0] + [m0 ^ (1 << j) for j in range(n)]:
        if any(bin(S ^ Phi).count('1') > 1 for S in sup): continue
        nu = [c[Phi | 1 << j] if not Phi >> j & 1 else -c[Phi ^ (1 << j)] for j in range(n)]
        if all(v >= 0 for v in nu): return Phi, c[Phi], nu
        if all(v <= 0 for v in nu): return Phi, -c[Phi], [-v for v in nu]
    return None

def _AB(ck, sf, u):
    Phi, C, nu = sf; n = ck.n; ys = ck.ys
    K0 = sum((nu[j] * u[j] for j in range(n) if not Phi >> j & 1), Fr(0)) + sum((Fr(nu[j]) / (2 * ys) for j in range(n) if Phi >> j & 1), Fr(0))
    b = {j: nu[j] * (ys**2 - (ys - u[j])**2) / (2 * ys) for j in range(n) if Phi >> j & 1}
    return K0, b

def logFC(ck, sf, U, den=1000):
    """interval lower bound of (1/2) log min_{T(r)} |P_L| by Lemma B.
    h(x) = sum_Phi x_j + (1/2) log m(A(x)),  A(x) = K0 + sum_Phi b_j exp(-2 x_j),  x_j = log rho_j in [log u_j, log(2y*-u_j)],
    m(A) = C^2 + A^2 if A >= |C| on the whole box (mode 1), else 2|C|A (mode 2). h is convex; we take the minimum over
    the box of its tangent plane at a rational point."""
    Phi, C, nu = sf; n = ck.n; u = [Fr(x, den) for x in U]
    if not all(0 < x < ck.ys for x in u): return None
    K0, b = _AB(ck, sf, u); C = abs(C)
    P = sorted(b); lo = {j: u[j] for j in P}; hi = {j: 2 * ck.ys - u[j] for j in P}
    Amin = K0 + sum((b[j] / hi[j]**2 for j in P), Fr(0))
    if Amin <= 0: return None
    mode = 1 if Amin >= C else 2
    val = lambda A: (C * C + A * A) if mode == 1 else 2 * C * A
    if not P: return L(val(K0)) / 2
    fK, fb, fC = float(K0), {j: float(b[j]) for j in P}, float(C)
    best = None
    starts = [{j: float(lo[j]) for j in P}, {j: float(hi[j]) for j in P}]
    rho = dict(starts[0])
    for _ in range(100):
        for j in P:
            A = fK + sum(fb[i] / rho[i]**2 for i in P)
            t = (2 * A * fb[j] / (fC * fC + A * A)) if mode == 1 else fb[j] / A
            rho[j] = min(max(math.sqrt(max(t, 1e-12)), float(lo[j])), float(hi[j]))
    starts.append(rho)
    for st in starts:
        Rr = {j: min(max(Fr(round(st[j] * 10**6), 10**6), lo[j]), hi[j]) for j in P}
        A = K0 + sum((b[j] / Rr[j]**2 for j in P), Fr(0))
        v = L(val(A)) / 2 + sum((L(Rr[j]) for j in P), iv.mpf(0))
        for j in P:
            g = (1 - 2 * A * b[j] / Rr[j]**2 / (C * C + A * A)) if mode == 1 else (1 - b[j] / Rr[j]**2 / A)
            e = lo[j] if g > 0 else hi[j]
            if g: v += G.ivq(g) * (L(e) - L(Rr[j]))
        if best is None or v.a > best.a: best = v
    return best

def EC(ck, sf, U, den=1000):
    v = logFC(ck, sf, U, den)
    return None if v is None else sum((ck.w(Fr(x, den)) for x in U), iv.mpf(0)) - v

def fEC(ck, sf, x):
    "float version: min over the box by coordinate descent"
    Phi, C, nu = sf; n = ck.n; y = ck.fy; C = abs(float(C))
    P = [j for j in range(n) if Phi >> j & 1]
    K0 = sum(float(nu[j]) * x[j] for j in range(n) if j not in P) + sum(float(nu[j]) for j in P) / (2 * y)
    b = {j: float(nu[j]) * (y * y - (y - x[j])**2) / (2 * y) for j in P}
    Amin = K0 + sum(b[j] / (2 * y - x[j])**2 for j in P)
    if Amin <= 0: return 1e3
    mode = 1 if Amin >= C else 2
    rho = {j: x[j] for j in P}
    for _ in range(40):
        for j in P:
            A = K0 + sum(b[i] / rho[i]**2 for i in P)
            t = (2 * A * b[j] / (C * C + A * A)) if mode == 1 else b[j] / A
            rho[j] = min(max(math.sqrt(max(t, 1e-12)), x[j]), 2 * y - x[j])
    A = K0 + sum(b[i] / rho[i]**2 for i in P)
    return float(ck.fw(x).sum()) - sum(math.log(rho[j]) for j in P) - .5 * math.log((C * C + A * A) if mode == 1 else 2 * C * A)

def propA(tab, n, H, a1):
    "True if log H^2 + sum ghat(a_j) > n log 2 (certified)"
    return (L(H) + sum((G.ivq(G.ghat(tab, a)[0]) for a in a1), iv.mpf(0)) - n * L(2)).a > 0

def main():
    av = sys.argv; STOP = float(av[av.index('--stop') + 1]) if '--stop' in av else 1e-3; R.STOP = STOP
    rows = [list(map(int, l.split())) for l in open(av[1])]; n = math.isqrt(len(rows[0]) - 2)
    ck = Chk(n, Fr(av[2]), Fr(av[3])); tab = G.load(av[4]); assert tab['s'] == ck.s and tab['eps'] == Fr(av[3])
    thr = -(n / 2) * math.log(2); ithr = -iv.mpf(n) / 2 * iv.log(iv.mpf(2))
    hmax = int(av[av.index('--hmax') + 1]) if '--hmax' in av else 10**9
    items = [(i, phi) for i in range(len(rows)) if rows[i][1] <= hmax for phi in range(1 << n)]
    if '--part' in av: k = av.index('--part'); items = [x for x in items if x[0] % int(av[k + 2]) == int(av[k + 1])]
    NOSEARCH = '--nosearch' in av
    seen = {}; out = open(av[av.index('--out') + 1], 'w') if '--out' in av else None; cache = {}
    cnt = dict(N=0, S=0, C=0); nA = 0; res = []
    for i, phi in items:
        k, H = rows[i][:2]; T = [rows[i][2 + n * a:2 + n * a + n] for a in range(n)]
        if i not in cache: cache = {i: fpoly(n, k, T)}
        c = flip(cache[i], n, phi); ky = key(c)
        if ky in seen: continue
        seen[ky] = 1; P1, a1 = P_and_a(c, n, [1] * n, 1); assert P1 == H
        isA = propA(tab, n, H, a1); nA += isA
        U = [1000] * n; m = (ck.EN(c, U) - ithr).b; typ = 'N'
        if not m < -STOP:
            U2 = [int(1000 * tab['u'][G.ghat(tab, a)[1]]) for a in a1]; m2 = (ck.EN(c, U2) - ithr).b
            if m2 < m: m, U = m2, U2
        sf = None
        if not m < -STOP:
            sf = sumform(c, n)
            if sf:
                for U2 in ([1000] * n, U):
                    e = EC(ck, sf, U2)
                    if e is not None and (e - ithr).b < m: m = (e - ithr).b; U = U2; typ = 'C'
                if not m < -STOP and not NOSEARCH:
                    v, u = search(ck, c, lambda x: 1e3 if np.any(x < .05) | np.any(x > ck.fy - .05) else fEC(ck, sf, x), [float(a) for a in a1], thr)
                    U2 = [round(x * 1000) for x in u]; e = EC(ck, sf, U2)
                    if e is not None and (e - ithr).b < m: m = (e - ithr).b; U = U2; typ = 'C'
        if not m < -STOP and not NOSEARCH:
            cc = ck.fprep(c); v, u = search(ck, c, lambda x: ck.fEN(cc, x), [float(a) for a in a1], thr)
            U2 = [round(x * 1000) for x in u]
            if all(0 < x < 1000 * ck.ys for x in U2):
                m2 = (ck.EN(c, U2) - ithr).b
                if m2 < m: m, U, typ = m2, U2, 'N'
        if not m < -STOP and not NOSEARCH:
            dec = ck.decomp(c)
            if dec and all(l in ((1, 0), (0, 1)) for l in dec[0]):
                v, u = search(ck, c, lambda x: 1e3 if np.any(x < .05) | np.any(x > ck.fy - .05) else R.fES(ck, dec, x), [float(a) for a in a1], thr)
                U2 = [round(x * 1000) for x in u]; e = ck.ES(dec, U2)
                if e is not None and (e - ithr).b < m: m = (e - ithr).b; U = U2; typ = 'S'
        cnt[typ] += 1; row = (float(m), H, k, i, phi, typ, U, int(isA)); res.append(row)
        if out: print(*row, sep='\t', file=out); out.flush()
    res.sort(reverse=True); bad = [r for r in res if not r[0] < 0]
    print(f"n={n} s={av[2]} eps={av[3]} items={len(items)} distinct P={len(res)} types={cnt} PropA applies={nA} FAIL={len(bad)} FAIL with PropA={sum(r[7] for r in bad)}")
    for r in (bad[:30] or res[:12]): print(' ', r)

if __name__ == '__main__': main()
