"""S6 = S5 with the F1 merge {3d,4d,5d} -> d (x/7 < d <= x/6, gcd(d,6)=1, F(d)<=x). Brute-force lcm check."""
import sys, math
from math import gcd
x = int(sys.argv[1])
src = open('fam345_check.py').read()
exec(src.split("divs = None")[0].replace("x = int(sys.argv[1])", ""))
F1 = [d for d in range(x // 7 + 1, x // 6 + 1) if gcd(d, 6) == 1 and F[d] <= x]
assert all(d not in S and {3*d, 4*d, 5*d} <= S for d in F1)
s5 = sum(1 / n for n in S)
for d in F1: S -= {3*d, 4*d, 5*d}; S.add(d)
g = sum(13 / (60 * d) for d in F1)
s6 = sum(1 / n for n in S)
print(f"x={x}: |F1|={len(F1)} gain*L={g*L:.4f} (1-S5)L={(1-s5)*L:.4f} (1-S6)L={(1-s6)*L:.4f} check={s6-s5-g:.1e}")
if x <= 8000:
    T = sorted(S); print("bad pairs:", sum(1 for i, a in enumerate(T) for b in T[i+1:] if a*b//gcd(a, b) <= x))
