"""Second review: (1) ranges of a,b,e from formula (5) for every box of Theorem 1, against the printed output (combinatorics only);
(2) synthetic tests of cert.classify; (3) strong-coupling limit; (4) time split Z / certificates."""
import sys, os, re, time, glob
F = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'files'); sys.path.insert(0, F)
from fractions import Fraction as Fr
from flint import fmpz_poly
import cert, vertical, horizontal
from math import log
def csets(Lx, Ly):
    n = Lx*Ly; nb = [sum(1 << d for d in range(n) if abs(c//Ly-d//Ly)+abs(c%Ly-d%Ly) == 1) for c in range(n)]
    out = []
    for T in range(1, 2**n):
        seen = T & -T
        while True:
            new = seen
            for c in range(n):
                if seen >> c & 1: new |= nb[c] & T
            if new == seen: break
            seen = new
        if seen == T: out.append((T, sum(4-bin(nb[c] & T).count('1') for c in range(n) if T >> c & 1)))
    return out
pr = {}
for f in glob.glob(F+'/output/isotropic_*.txt'):
    for m in re.finditer(r'box (\d)x(\d), (\d) layer.*?r=1/1.*?\n.*?a in \[(\d+), (\d+)\],  b in \[(\d+), (\d+)\]', open(f).read()):
        g = tuple(map(int, m.groups())); pr.setdefault(g[:2], set()).add(g[3:])
for Lx, Ly in [(k, 1) for k in range(2, 9)]+[(2, 2), (3, 2), (4, 2), (5, 2)]:
    n = Lx*Ly; cs = csets(Lx, Ly); A_ = []; B_ = []; E_ = []
    for i in range(n):
        for j in range(i+1, n):
            de = abs(i//Ly-j//Ly)+abs(i%Ly-j%Ly); c2 = [(T, p) for T, p in cs if T >> i & 1 and T >> j & 1]
            A_.append(min(2*de+2, de+4))
            for S in range(2**n):
                if S >> i & 1 or S >> j & 1: continue
                U = S | 1 << i | 1 << j; e = min(p+2*bin(T & ~U).count('1') for T, p in c2)
                E_.append(e); B_.append(6*bin(S).count('1')+6+e)
    r = (min(A_), max(A_), min(B_), max(B_)); print(Lx, Ly, 'a,b by (5):', r, 'e:', min(E_), max(E_), 'printed:', pr.get((Lx, Ly)), 'OK' if pr.get((Lx, Ly)) == {r} else 'DIFF', flush=True)
print('--- synthetic')
p = lambda *c: fmpz_poly(list(c))
t = p(-1, 2); q = p(-1, 3); s = p(-2, 5)
for name, P in [('(2y-1)^2', t*t), ('(3y-1)(2y-1)^2', q*t*t), ('-(3y-1)(2y-1)^2', -q*t*t), ('(3y-1)^3 (5y-2)^4 (2y-1)', q**3*s**4*t), ('-(1+y)', -p(1, 1)), ('(3y-1)^2(2y-1)^2', q*q*t*t),
                ('irr even (y^2+y-1)^2(3y-1)', p(-1, 1, 1)**2*q)]:
    print(name, cert.classify(P), 'betas y=1/3,2/5,1/2,golden:', [round(-2*log(v), 6) for v in (1/3, .4, .5, .6180339887)] )
print('--- strong coupling'); Z, _ = vertical.allZ(4, 1, 1, '0')
phi = lambda m: (Fr(3, 2)*Fr(2, 3)**m+Fr(5, 3))/(Fr(2, 3)**m+2)
print('formula', float(2*phi(5)*(phi(8)-phi(5))))
def ev(P, x):
    v = Fr(0)
    for c in reversed([int(k) for k in P.coeffs()]): v = v*x+c
    return v
for k in (3, 5, 7):
    y = 1-Fr(1, 10**k); r = ev(Z[13], y)*ev(Z[4], y)/(ev(Z[5], y)*ev(Z[12], y))-1; print(k, float(r*Fr(10)**(6*k)))
print('--- time split')
for f, a in [(horizontal, (6, 1, 1)), (horizontal, (3, 2, 1)), (vertical, (3, 2, 1)), (vertical, (4, 1, 4))]:
    t0 = time.time(); Z, e = f.allZ(*a); t1 = time.time(); so = sys.stdout; sys.stdout = open(os.devnull, 'w'); cert.check_all(Z, a[0]*a[1], e); sys.stdout = so
    print(f.__name__, a, 'Z %.2fs certificates %.2fs' % (t1-t0, time.time()-t1), flush=True)
