"""Second pass: the cases that the first pass (recheck7.py --nosearch) left with a margin >= 0.
For each, in this order: Lemma R (rigid.py) with a search for u; then the searches of recheck7 (types N, C, S).
usage: python pass2.py classes.txt s eps gtable.json pass1_part*.tsv --out pass2.tsv [--thr x]
  --thr x   (last argument) redo the cases with margin >= x instead of >= 0, and keep searching until the margin is below x
tsv columns as in recheck7 (type R added)."""
import sys, math, glob
from fractions import Fraction as Fr
import numpy as np
from scipy.optimize import minimize
from mpmath import iv
import recheck as R, gtable as G, rigid as rg
from recheck7 import Chk, fpoly, flip, P_and_a, L, search, sumform, EC, fEC

def main():
    av = sys.argv; rows = [list(map(int, l.split())) for l in open(av[1])]; n = math.isqrt(len(rows[0]) - 2)
    ck = Chk(n, Fr(av[2]), Fr(av[3])); tab = G.load(av[4]); R.STOP = 0.005
    thr = -(n / 2) * math.log(2); ithr = -iv.mpf(n) / 2 * iv.log(iv.mpf(2)); fs = float(ck.s)
    THR = float(av[av.index('--thr') + 1]) if '--thr' in av else 0.
    av = av[:av.index('--thr')] if '--thr' in av else av
    o = av.index('--out'); out = open(av[o + 1], 'w'); todo = []
    for fn in av[5:o]:
        for l in open(fn):
            p = l.rstrip('\n').split('\t')
            if not float(p[0]) < THR: todo.append(p)
    print('cases to do', len(todo), flush=True); res = []
    for p in todo:
        H, k, i, phi, isA = int(p[1]), int(p[2]), int(p[3]), int(p[4]), int(p[7]); m = float(p[0]); U = eval(p[6]); typ = p[5]
        T = [rows[i][2 + n * a:2 + n * a + n] for a in range(n)]; c = flip(fpoly(n, k, T), n, phi)
        P1, a1 = P_and_a(c, n, [1] * n, 1); assert P1 == H
        rp = rg.rigid_part(c, n)
        if rp:
            arr = rg.as_arrays(rp)
            obj = lambda u: 1e3 if (u.min() < .05 or u.max() > fs + .95) else float(ck.fw(u).sum()) - .5 * math.log(max(rg.fPrig(arr, u), 1e-300)) - thr
            best = (1e9, None)
            for u0 in (np.ones(n), np.full(n, .7), np.array(U) / 1000, np.full(n, 1.3), np.array([.4 if a < .3 else 1.3 if a > .7 else 1. for a in map(float, a1)])):
                r = minimize(obj, u0, method='Nelder-Mead', options=dict(maxiter=3000, xatol=1e-4, fatol=1e-8))
                if r.fun < best[0]: best = (r.fun, r.x)
            U2 = [round(x * 1000) for x in best[1]]
            if all(0 < x < 1000 * ck.ys for x in U2):
                e = sum((ck.w(Fr(x, 1000)) for x in U2), iv.mpf(0)) - L(rg.Prig(rp, [Fr(x, 1000) for x in U2])) / 2
                if (e - ithr).b < m: m = (e - ithr).b; U = U2; typ = 'R'
        if not m < THR:
            sf = sumform(c, n)
            if sf:
                v, u = search(ck, c, lambda x: 1e3 if np.any(x < .05) | np.any(x > ck.fy - .05) else fEC(ck, sf, x), [float(a) for a in a1], thr)
                U2 = [round(x * 1000) for x in u]; e = EC(ck, sf, U2)
                if e is not None and (e - ithr).b < m: m = (e - ithr).b; U = U2; typ = 'C'
        if not m < THR:
            cc = ck.fprep(c); v, u = search(ck, c, lambda x: ck.fEN(cc, x), [float(a) for a in a1], thr)
            U2 = [round(x * 1000) for x in u]
            if all(0 < x < 1000 * ck.ys for x in U2):
                m2 = (ck.EN(c, U2) - ithr).b
                if m2 < m: m, U, typ = m2, U2, 'N'
        if not m < THR:
            dec = ck.decomp(c)
            if dec and all(l in ((1, 0), (0, 1)) for l in dec[0]):
                v, u = search(ck, c, lambda x: 1e3 if np.any(x < .05) | np.any(x > ck.fy - .05) else R.fES(ck, dec, x), [float(a) for a in a1], thr)
                U2 = [round(x * 1000) for x in u]; e = ck.ES(dec, U2)
                if e is not None and (e - ithr).b < m: m = (e - ithr).b; U = U2; typ = 'S'
        row = (float(m), H, k, i, phi, typ, U, isA); res.append(row); print(*row, sep='\t', file=out); out.flush()
    res.sort(reverse=True); bad = [r for r in res if not r[0] < 0]
    cnt = {}
    for r in res: cnt[r[5]] = cnt.get(r[5], 0) + 1
    print(f"second pass: cases={len(res)} types={cnt} FAIL={len(bad)} of which Proposition A applies={sum(r[7] for r in bad)}")
    for r in (bad[:40] or res[:12]): print(' ', r)
if __name__ == '__main__': main()
