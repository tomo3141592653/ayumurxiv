"""Final verification of the certificates of one order.  Nothing is searched here.

1. Every case (class, phi) of the list is visited; its polynomial f and the key of P_L are recomputed.
2. Each key must have a certificate row (margin, H^2, k, class, phi, type, 1000u, A) in the tsv files.  Later files
   override earlier ones for the same (class, phi).
3. The inequality of the row is evaluated again at its point u with its type:
      N  Lemma 4.2 / (4.2)      E = sum w(u_j) - (1/2)[log P_L(u) + sum log m(a_j(u),u_j)]
      C  Lemma B                E = sum w(u_j) - logFC
      S  Lemma 5.1 / (5.3)      E = sum w(u_j) - logF
      R  Lemma R                E = sum w(u_j) - (1/2) log P^rig(u)
   and E + (n/2) log 2 < 0 is tested on the upper end of the interval.  0 < u_j < 1+s is tested first.
usage: python verify_certs.py classes.txt s eps file.tsv [file.tsv ...]   (.xz files are read directly)"""
import sys, math, lzma
from fractions import Fraction as Fr
from mpmath import iv
import rigid as rg
from recheck7 import Chk, fpoly, flip, key, L, sumform, EC

def op(fn): return lzma.open(fn, 'rt') if fn.endswith('.xz') else open(fn)
def main():
    av = sys.argv; rows = [list(map(int, l.split())) for l in open(av[1])]; n = math.isqrt(len(rows[0]) - 2)
    ck = Chk(n, Fr(av[2]), Fr(av[3])); ithr = -iv.mpf(n) / 2 * iv.log(iv.mpf(2)); cert = {}
    for fn in av[4:]:
        for l in op(fn):
            p = l.rstrip('\n').split('\t'); cert[(int(p[3]), int(p[4]))] = (p[5], eval(p[6]), int(p[1]), int(p[2]))
    done = {}; pending = {}; cnt = {}; worst = {}; ncase = 0
    for i in range(len(rows)):
        k, H = rows[i][:2]; T = [rows[i][2 + n * a:2 + n * a + n] for a in range(n)]; f0 = fpoly(n, k, T)
        for phi in range(1 << n):
            ncase += 1; c = flip(f0, n, phi); ky = key(c)
            if ky in done: continue
            if (i, phi) not in cert: pending[ky] = (i, phi); continue
            typ, U, H2, k2 = cert[(i, phi)]; assert (H2, k2) == (H, k) and len(U) == n
            assert all(0 < x < 1000 * ck.ys for x in U)
            u = [Fr(x, 1000) for x in U]
            if typ == 'N': e = ck.EN(c, U)
            elif typ == 'C': e = EC(ck, sumform(c, n), U)
            elif typ == 'S': e = ck.ES(ck.decomp(c), U)
            elif typ == 'R': e = sum((ck.w(x) for x in u), iv.mpf(0)) - L(rg.Prig(rg.rigid_part(c, n), u)) / 2
            else: raise ValueError(typ)
            m = (e - ithr).b; assert m < 0, (i, phi, typ, U, m)
            done[ky] = 1; pending.pop(ky, None); cnt[typ] = cnt.get(typ, 0) + 1
            if typ not in worst or m > worst[typ][0]: worst[typ] = (float(m), H, k, i, phi, U)
    missing = [v for ky, v in pending.items() if ky not in done]
    print(f"n={n} s={av[2]} eps={av[3]}: classes={len(rows)} cases={ncase} distinct P={len(done)} verified by type={cnt} without certificate={len(missing)}")
    for t in sorted(worst): print(f"  largest margin of type {t}: {worst[t]}")
    print("ALL VERIFIED" if not missing else f"MISSING {missing[:10]}")
if __name__ == '__main__': main()
