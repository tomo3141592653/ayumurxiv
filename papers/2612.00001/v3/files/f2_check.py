"""S7 = S6 with the F2 merge {3d,4d,5d,7d} -> d (x/11 < d <= x/7, P^-(d) >= 7, F(d) <= x). Brute-force lcm check."""
import sys, math
from math import gcd
x = int(sys.argv[1])
src = open('fam345_check.py').read()
exec(src.split("divs = None")[0].replace("x = int(sys.argv[1])", ""))
for d in [d for d in range(x // 7 + 1, x // 6 + 1) if gcd(d, 6) == 1 and F[d] <= x]: S -= {3*d, 4*d, 5*d}; S.add(d)
F2 = [d for d in range(x // 11 + 1, x // 7 + 1) if spf[d] >= 7 and F[d] <= x]
assert all(d not in S and {3*d, 4*d, 5*d, 7*d} <= S for d in F2)
s6 = sum(1 / n for n in S)
for d in F2: S -= {3*d, 4*d, 5*d, 7*d}; S.add(d)
g = sum(31 / (420 * d) for d in F2)
s7 = sum(1 / n for n in S)
print(f"x={x}: |F2|={len(F2)} gain*L={g*L:.4f} (1-S6)L={(1-s6)*L:.4f} (1-S7)L={(1-s7)*L:.4f} check={s7-s6-g:.1e}")
if x <= 8000:
    T = sorted(S); print("bad pairs:", sum(1 for i, a in enumerate(T) for b in T[i+1:] if a*b//gcd(a, b) <= x))
