"""4x1 one layer: the rational point where codex says D<0 just below r_* (pair i=0, j=3, S={1}, zero-based)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))   # vertical.py, all_r.py, cert.py are from ayumuRxiv:2612.00034v2
from fractions import Fraction as Fr
from math import log
from flint import fmpz_poly
from all_r import table
ZERO = fmpz_poly([0])
n = 4; M = table(4, 1)
Z = [[sum((M[e][k] * (-1)**bin(e & A).count('1') for e in range(2**n)), ZERO) for k in range(4 * n + 1)] for A in range(2**n)]
z, w = Fr(527571335, 10**9), Fr(9998694118, 10**10)
ev = lambda p, x: sum((Fr(int(c)) * x**i for i, c in enumerate(p.coeffs())), Fr(0))
val = lambda A: sum((ev(c, z) * w**k for k, c in enumerate(Z[A]) if c != 0), Fr(0))
i, j, S = 0, 3, 0b0010
R = val(S | 1 << i | 1 << j) * val(S) / (val(S | 1 << i) * val(S | 1 << j)) - 1
print("ratio-1 =", float(R), " r = log w / log z =", log(w) / log(z), " beta = -2 log z =", -2 * log(z))
