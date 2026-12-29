"""Tests of the exact sign determination in cert.py on polynomials with known roots (rational roots that fall on
bisection points, roots of even multiplicity inside and outside a negative interval, irrational roots, roots closer
than the refinement width). Checked: the number of negative intervals, the zeros without change of sign, and the sign
of P on a grid and at extra points between close roots.
usage: python test_cert.py"""
from fractions import Fraction as Fr
from flint import fmpz_poly
from cert import negative_intervals, classify

def poly(roots, lead=1):
    P = fmpz_poly([lead])
    for r, mult in roots:
        r = Fr(r); f = fmpz_poly([-r.numerator, r.denominator])
        for _ in range(mult): P = P * f
    return P

def sign_at(P, y):
    v = Fr(0)
    for c in reversed([int(t) for t in P.coeffs()]): v = v * y + c
    return (v > 0) - (v < 0)

# name: (polynomial, number of negative intervals, number of zeros without change of sign, extra test points)
H = Fr(1, 2); E = Fr(1, 10**13)
cases = {
 "roots 1/4,1/2,3/4": (poly([(Fr(1,4),1),(H,1),(Fr(3,4),1)]), 2, 0, []),
 "roots 1/8,1/4,3/8,1/2": (poly([(Fr(1,8),1),(Fr(1,4),1),(Fr(3,8),1),(H,1)], -1), 3, 0, []),
 "roots 1/4,1/3,1/2 (root between two rational end points, not at a midpoint)": (poly([(Fr(1,4),1),(Fr(1,3),1),(H,1)]), 2, 0, []),
 "roots 1/4,5/16,1/2, leading coefficient negative": (poly([(Fr(1,4),1),(Fr(5,16),1),(H,1)], -1), 2, 0, []),
 "double root 1/2 inside a negative interval": (poly([(Fr(1,4),1),(H,2),(Fr(3,4),1)]), 1, 1, []),
 "double root 1/8 outside": (poly([(Fr(1,8),2),(H,1)], -1), 1, 1, []),
 "triple 1/3, quadruple 2/3": (poly([(Fr(1,3),3),(Fr(2,3),4)]), 1, 1, []),
 "irrational roots of 2y^2-1 and 3y^2-1": (fmpz_poly([-1,0,2]) * fmpz_poly([-1,0,3]) * fmpz_poly([1,1]), 1, 0, [Fr(16,25)]),
 "negative everywhere": (poly([(Fr(2),1)]) * fmpz_poly([1,0,1]), 1, 0, []),
 "roots 1/2 and 1/2+1e-13 (closer than the refinement width)": (poly([(H,1),(H+E,1)]), 1, 0, [H+E/2, H-E, H+2*E]),
 "roots 1/2-1e-13 and 1/2 (touching from the left)": (poly([(H-E,1),(H,1)]), 1, 0, [H-E/2, H-2*E, H+E]),
 "y(1-y) times roots 1/2, 5/8": (poly([(Fr(0),1),(Fr(1),1),(H,1),(Fr(5,8),1)]), 2, 0, []),
}
ok = True
for name, (P, nneg, ntouch, extra) in cases.items():
    neg, touch = negative_intervals(P)
    if len(neg) != nneg or len(touch) != ntouch:
        ok = False; print("WRONG COUNT", name, len(neg), len(touch))
    for l, r in touch:                                      # every reported zero without change of sign is enclosed
        if not (l == r and sign_at(P, l) == 0) and not (sign_at(P, l) == sign_at(P, r) != 0 and r - l < Fr(1, 10**11)):
            ok = False; print("WRONG TOUCH", name, l, r)
    grid = [Fr(k, 997) for k in range(1, 997)] + extra      # 997 is prime: no grid point is one of the rational roots
    for y in grid:
        inside = any(l1 <= y <= r0 for (l0, l1), (r0, r1) in neg)
        near = any(l0 <= y <= l1 or r0 <= y <= r1 for (l0, l1), (r0, r1) in neg)   # within an enclosure of an end point
        s = sign_at(P, y)
        if (s < 0 and not (inside or near)) or (s > 0 and inside and not near):
            ok = False; print("WRONG", name, y, s, inside)
    print(f"{name}: {classify(P)}   negative intervals {[(float(l1), float(r0)) for (l0,l1),(r0,r1) in neg]}  touch {[float(l) for l,_ in touch]}")
print("ALL TESTS PASSED" if ok else "FAILURE")
