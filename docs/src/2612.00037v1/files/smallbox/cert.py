"""Exact tools shared by all programs: dual weights as integer polynomials, the positivity certificate, root isolation.

Everything is integer arithmetic (python-flint fmpz_poly, Python int, fractions.Fraction). No floating point enters a
decision; floats appear only when a rational enclosure of a root is printed as a value of beta.

Model: Z_6 lattice gauge theory, Wilson action, plaquette weight w(f)=exp(-beta(1-cos(2 pi f/6))) = z^{e(f)} with
z=exp(-beta/2) and e=(0,1,3,4,3,1).  0<beta<infinity  <=>  0<z<1.
"""
import sys
from fractions import Fraction as Fr
from flint import fmpz_poly

E6 = (0, 1, 3, 4, 3, 1)                      # exponent of z in w(f), f=0..5
COS2 = (2, 1, -1, -2, -1, 1)                 # 2cos(pi k/3), k=0..5


def mono(k):
    return fmpz_poly([0] * k + [1])


def hpoly(e=1):
    """h_s = sum_f w(f) cos(pi s f/3), s=0..5, as polynomials in y where z=y^e.
    h_0=1+2z+2z^3+z^4, h_1=1+z-z^3-z^4, h_2=1-z-z^3+z^4, h_3=1-2z+2z^3-z^4."""
    out = []
    for s in range(6):
        p = fmpz_poly([0])
        for f in range(6):
            p = p + mono(E6[f] * e) * COS2[s * f % 6]
        co = [int(c) for c in p.coeffs()]
        assert all(c % 2 == 0 for c in co)
        out.append(fmpz_poly([c // 2 for c in co]))
    return out


def strip(P):
    """P = y^a (1-y)^b R with R(0)!=0, R(1)!=0. Returns (a, b, R). P must be non-zero."""
    y = fmpz_poly([0, 1]); om = fmpz_poly([1, -1]); a = b = 0
    while P(0) == 0:
        P, r = divmod(P, y); assert r == 0; a += 1
    while P(1) == 0:
        P, r = divmod(P, om); assert r == 0; b += 1
    return a, b, P


def shifted(R):
    """Integer coefficients of Q(u) = (1+u)^d R(1/(1+u)), d=deg R.  For u>0, sign Q(u) = sign R(1/(1+u)),
    and u in (0,inf) <-> y=1/(1+u) in (0,1)."""
    rev = fmpz_poly([int(t) for t in R.coeffs()][::-1])     # rev(x) = sum_k r_k x^{d-k}
    return [int(t) for t in rev(fmpz_poly([1, 1])).coeffs()]   # exact composition rev(1+u) = sum_k r_k (1+u)^{d-k}


def variations(co):
    s = [c for c in co if c != 0]
    return sum(1 for p, q in zip(s, s[1:]) if (p > 0) != (q > 0))


def sign_by_coefficients(P):
    """+1 / -1 if the certificate proves P>0 / P<0 on the whole of 0<y<1, 0 if P is the zero polynomial,
    None if the coefficients of Q have mixed signs (no conclusion).
    Certificate: P=y^a(1-y)^b R; all coefficients of Q(u)=(1+u)^d R(1/(1+u)) are >=0 (and Q!=0 since R!=0),
    hence Q(u)>0 for u>0, hence R>0 and P>0 on 0<y<1."""
    if P == 0:
        return 0
    _, _, R = strip(P)
    q = shifted(R)
    if all(t >= 0 for t in q):
        return 1
    if all(t <= 0 for t in q):
        return -1
    return None


# ---- exact isolation of the roots in (0,1) (used only for the model with the plane removed, where (1) fails) ----

def _on_interval(f, l, r):
    """Integer polynomial g with g(t) = c f(l+(r-l)t), c>0, for rationals l<r."""
    d = f.degree(); l = Fr(l); r = Fr(r); w = r - l
    co = [Fr(int(t)) for t in f.coeffs()]
    g = [Fr(0)]
    for c in reversed(co):                    # Horner in (l + w t)
        ng = [Fr(0)] * (len(g) + 1)
        for i, t in enumerate(g):
            ng[i] += t * l; ng[i + 1] += t * w
        ng[0] += c; g = ng
    g = g[:d + 1]
    from math import lcm
    m = 1
    for t in g:
        m = lcm(m, t.denominator)
    return fmpz_poly([int(t * m) for t in g])


def _eval(f, x):
    x = Fr(x); v = Fr(0)
    for c in reversed([int(t) for t in f.coeffs()]):
        v = v * x + c
    return v


def isolate(f, l=Fr(0), r=Fr(1)):
    """Disjoint open intervals (l_i, r_i), each containing exactly one root of the squarefree integer polynomial f,
    together covering all roots of f in the open interval (l, r); plus the list of rational roots hit at midpoints.
    Descartes' rule after the Moebius map (Vincent-Collins-Akritas bisection): 0 variations -> no root,
    1 variation -> exactly one root."""
    out = []; exact = []
    stack = [(Fr(l), Fr(r))]
    while stack:
        a, b = stack.pop()
        g = _on_interval(f, a, b)
        if g(0) == 0 or g(1) == 0:            # an endpoint is a root: remove the factor, the open interval is what counts
            _, _, g = strip(g)
        v = variations(shifted(g))
        if v == 0:
            continue
        if v == 1:
            out.append((a, b)); continue
        m = (a + b) / 2
        if _eval(f, m) == 0:
            exact.append(m)
        stack += [(a, m), (m, b)]
    return sorted(out), sorted(exact)


def refine(f, a, b, width=Fr(1, 10**12)):
    """Shrink an isolating interval (a,b) of f (exactly one root inside, simple) by bisection with exact signs.
    An end point may itself be a different root of f; the sign is then taken from the other end point, or, if both
    end points are roots, from the derivative at a (f is squarefree, so f'(a)!=0 gives the sign of f just right of a)."""
    sa = _eval(f, a); sb = _eval(f, b)
    if sa == 0 and sb == 0:
        da = _eval(f.derivative(), a); assert da != 0
        left_positive = da > 0
    else:
        left_positive = (sa > 0) if sa != 0 else (sb < 0)   # sign of f just left of the isolated root
    while b - a > width:
        m = (a + b) / 2; sm = _eval(f, m)
        if sm == 0:
            return m, m
        if (sm > 0) == left_positive:
            a = m
        else:
            b = m
    return a, b


def _sign_between(g, l0, l1, r0, r1):
    """Sign (as a rational of that sign) of the squarefree polynomial g between two consecutive roots in [0,1], given
    their enclosures [l0,l1] and [r0,r1] (an exact root, or 0 or 1, has l0==l1). If the enclosures are separated,
    g is evaluated at the midpoint of the gap. If they touch (l1==r0=c): when c is not a root, g(c) decides; when c
    is an exact root, the derivative there does (g'(c) just right of c, -g'(c) just left of c)."""
    if l1 < r0:
        v = _eval(g, (l1 + r0) / 2)
    else:
        c = l1; v = _eval(g, c)
        if v == 0:
            d = _eval(g.derivative(), c)
            v = d if l0 == l1 else -d                       # the gap lies right of the exact root c, or left of it
    assert v != 0
    return v


def negative_intervals(P):
    """For a non-zero integer polynomial P: the list of maximal open sub-intervals of 0<y<1 on which P<=0 with P<0
    except at the points of the second list, each as ((lo_enclosure), (hi_enclosure)) with rational enclosures of the
    end points (an end point 0 or 1 is exact), and the list of enclosures of the points in (0,1) where P vanishes
    without changing sign (these may lie inside or outside the intervals of the first list).
    Method: P = y^a (1-y)^b * const * prod f_i^{e_i} with f_i irreducible over Z (flint). Only factors with odd e_i
    change the sign. Their product g is squarefree; its roots in (0,1) are isolated exactly; between consecutive
    roots the sign of P is the sign of const*g at one rational point (the even part is a square)."""
    a, b, R = strip(P)
    cst, fac = R.factor()
    g = fmpz_poly([1]); even = fmpz_poly([1])
    for f, e in fac:
        if f.degree() < 1:
            continue
        if e % 2:
            g = g * f
        else:
            even = even * f
    iv, ex = isolate(g) if g.degree() > 0 else ([], [])
    roots = [refine(g, l, r) for l, r in iv] + [(m, m) for m in ex]
    roots.sort()
    touch = []                                # points of (0,1) where P vanishes without changing sign
    if even.degree() > 0:
        sq = even
        while True:                           # squarefree part of the even factor
            d = sq.gcd(sq.derivative())
            if d.degree() < 1:
                break
            sq, _ = divmod(sq, d)
        i2, e2 = isolate(sq)
        touch = sorted([refine(sq, l, r) for l, r in i2] + [(m, m) for m in e2])
    pts = [(Fr(0), Fr(0))] + roots + [(Fr(1), Fr(1))]
    neg = []
    for (l0, l1), (r0, r1) in zip(pts[:-1], pts[1:]):
        s = int(cst) * _sign_between(g, l0, l1, r0, r1)
        if s < 0:
            neg.append(((l0, l1), (r0, r1)))
    return neg, touch


def beta_of(y, e=1):
    """beta for y (z=y^e), as float, for printing only."""
    from math import log, inf
    return inf if y == 0 else -2 * e * log(float(y))


def classify(P, e=1):
    """(kind, detail) with kind one of
    'zero'    P is the zero polynomial
    'pos'     P>0 on all of 0<y<1 (proved)
    'nonneg'  P>=0 on 0<y<1 with P=0 at finitely many points, which are listed
    'neg'     P<=0 on the listed open intervals of beta, with P<0 there except at the listed zeros without change of
              sign, and P>=0 elsewhere"""
    s = sign_by_coefficients(P)
    if s == 0:
        return 'zero', ''
    if s == 1:
        return 'pos', 'coefficients'
    neg, touch = negative_intervals(P)
    tz = ('; P=0 without change of sign at beta = ' + ', '.join(f"{beta_of(l, e):.6f}" for l, _ in touch)) if touch else ''
    if not neg:
        return ('nonneg', 'factorisation' + tz) if touch else ('pos', 'factorisation')
    txt = []
    for (l0, l1), (r0, r1) in neg:            # y in (l, r)  <->  beta in (beta(r), beta(l)); root enclosures have width 1e-12
        lo = beta_of(r1, e) if r1 < 1 else 0.0
        txt.append(f"({lo:.6f}, {beta_of(l0, e):.6f})")
    return 'neg', 'beta in ' + ' u '.join(txt) + tz


def check_all(Z, n, e=1, label=''):
    """Z: dict mask -> fmpz_poly (partition function with the charge-3 loop around region `mask`), n cells.
    Checks Z(S)>0 for every S, and P = Z(S+i+j)Z(S) - Z(S+i)Z(S+j) for every pair of cells i<j and every S avoiding them.
    Prints a summary and returns the list of pairs not proved positive."""
    import itertools
    zpos = sum(1 for S in range(2**n) if sign_by_coefficients(Z[S]) == 1)
    res = {}; bad = []; eq = []; npairs = 0; maxdeg = 0; ar = [10**9, 0]; br = [10**9, 0]
    for i in range(n):
        for j in range(i + 1, n):
            oth = [x for x in range(n) if x not in (i, j)]
            for bits in itertools.product((0, 1), repeat=len(oth)):
                S = sum(1 << x for x, t in zip(oth, bits) if t)
                P = Z[S | 1 << i | 1 << j] * Z[S] - Z[S | 1 << i] * Z[S | 1 << j]
                npairs += 1; maxdeg = max(maxdeg, P.degree())
                v = classify(P, e)
                if P != 0:
                    a, b, _ = strip(P); ar = [min(ar[0], a), max(ar[1], a)]; br = [min(br[0], b), max(br[1], b)]
                res[v] = res.get(v, 0) + 1
                if v[0] not in ('pos', 'nonneg'):
                    bad.append((i, j, ''.join(str(t) for t in (S >> x & 1 for x in range(n))), v))
                elif v[0] == 'nonneg':
                    eq.append((i, j, ''.join(str(t) for t in (S >> x & 1 for x in range(n))), v))
    print(f"{label}: deg Z={Z[0].degree()}  Z(S)>0 for {zpos}/{2**n} regions  triples (i,j,S)={npairs}  max deg P={maxdeg}")
    print(f"    P = y^a (1-y)^b R:  a in [{ar[0]}, {ar[1]}],  b in [{br[0]}, {br[1]}]")
    for k, c in sorted(res.items(), key=lambda t: -t[1]):
        print(f"    {c:6d}  {k[0]}  {k[1]}")
    if zpos != 2**n:
        print("    RESULT: some Z(S) not certified positive")
    elif bad:
        print(f"    RESULT: P<0 somewhere for {len(bad)} triples (cells i,j; S as a 0/1 string over the cells):")
    elif eq:
        print(f"    RESULT: D>=0 for all beta>0 and all A,B (proved); D=0 at isolated beta for {len(eq)} triple(s):")
    else:
        print("    RESULT: D>0 for all beta>0 and all A,B with A\\B, B\\A non-empty (proved)")
    for i, j, S, v in bad + eq:
        print(f"      i={i} j={j} S={S}  {v[1]}")
    sys.stdout.flush()
    return bad
