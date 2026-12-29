"""Section 4: the decoupled plane (r=0), one layer. The polynomial P_{1,3,{2}} of the 3x1 box (Theorem 2(c)) and
P_{1,4,{3}} of the 4x1 box (Theorem 2(a)) share an irreducible integer factor of degree 44, with multiplicity 2 and 1.
Its only root in 0<y<1 is at beta ~ 1.702583. Usage: python common_factor.py"""
import math
from vertical import allZ
import cert


def P(Z, i, j, S):
    return Z[S | 1 << i | 1 << j] * Z[S] - Z[S | 1 << i] * Z[S | 1 << j]


fac = {}
for Lx, i, j, S, name in [(3, 0, 2, 0b010, '3x1 P(1,3,{2})'), (4, 0, 3, 0b0100, '4x1 P(1,4,{3})')]:
    Z, _ = allZ(Lx, 1, 1, '0')
    c, fs = P(Z, i, j, S).factor()
    fac[name] = {str(f): (f, m) for f, m in fs}
    print(name, ' factors (degree, multiplicity):', sorted((f.degree(), m) for f, m in fs))
a, b = fac['3x1 P(1,3,{2})'], fac['4x1 P(1,4,{3})']
for k in a:
    if k in b and a[k][0].degree() > 4:
        f = a[k][0]
        iv, exact = cert.isolate(f)
        iv = [cert.refine(f, l, r) for l, r in iv]
        print(f'common factor of degree {f.degree()}: multiplicity {a[k][1]} and {b[k][1]};',
              'roots in (0,1):', [f'beta in ({-2*math.log(float(r)):.7f}, {-2*math.log(float(l)):.7f})' for l, r in iv], exact)
