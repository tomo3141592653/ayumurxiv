"""Exact rational values quoted in the text (printed as decimals at the end).
usage: python values.py"""
from fractions import Fraction as Fr
import vertical


def ev(p, y):
    v = Fr(0)
    for c in reversed([int(t) for t in p.coeffs()]):
        v = v * y + c
    return v


# Section 4: 4x1 cells, one layer, plane removed, A={1,3}, B={3,4} (cells numbered from 1), at z = 3/5 and z = 1/2
Z, _ = vertical.allZ(4, 1, 1, '0')
A, B = 0b0101, 0b1100                      # bit k = cell k+1
for y in (Fr(3, 5), Fr(1, 2), Fr(2, 5)):
    ratio = ev(Z[A | B], y) * ev(Z[A & B], y) / (ev(Z[A], y) * ev(Z[B], y))
    from math import log
    print(f"4x1, d=1, r=0, z={y} (beta={-2*log(float(y)):.4f}): W(AuB)W(AnB)/(W(A)W(B)) - 1 = {float(ratio - 1):.6e}")
