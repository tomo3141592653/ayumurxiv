"""Check the (2,3)-merge: D = {d odd, x/4 < d <= x/3, F(d) <= x}; replace {2d, 3d} by d in S2."""
import sys, math
from math import gcd
x = int(sys.argv[1])
exec(open('combine_check.py').read().split("L = math.log(x)")[0].replace("x = int(sys.argv[1])", ""))
L = math.log(x)
D = [d for d in range(x // 4 + 1, x // 3 + 1) if d % 2 == 1 and F[d] <= x]
assert all(2 * d in S2 and 3 * d in S2 and d not in S2 for d in D)
S3 = set(S2)
for d in D:
    S3 -= {2 * d, 3 * d}; S3.add(d)
g23 = sum(1 / (6 * d) for d in D)
print(f"x={x}: |D|={len(D)} gain23*L={g23 * L:.4f}  (1-S2)L={(1 - sum(1/n for n in S2)) * L:.4f} (1-S3)L={(1 - sum(1/n for n in S3)) * L:.4f}")
if x <= 5000:
    S = sorted(S3); print("bad pairs:", sum(1 for i, a in enumerate(S) for b in S[i + 1:] if a * b // gcd(a, b) <= x))
