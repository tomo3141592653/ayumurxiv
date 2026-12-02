"""Exploration: greedy 'merge' moves on S2 (halving + B'): insert d, remove every b in S with lcm(d,b) <= x,
whenever 1/d exceeds the removed reciprocal sum. Repeats passes until no move."""
import sys, math
from math import gcd
x = int(sys.argv[1])
exec(open('combine_check.py').read().split("L = math.log(x)")[0].replace("x = int(sys.argv[1])", ""))
S = set(S2); L = math.log(x)
divs = [[] for _ in range(x + 1)]
for g in range(1, x + 1):
    for m in range(g, x + 1, g): divs[m].append(g)
start = (1 - sum(1 / a for a in S)) * L
moves = 0
log = []
for it in range(6):
    changed = 0
    for d in range(x, 1, -1):
        if d in S: continue
        conf = set()
        for g in divs[d]:
            lim = x * g // d
            for b in range(g, lim + 1, g):
                if b in S and d * b // gcd(d, b) <= x: conf.add(b)
        if 1 / d > sum(1 / b for b in conf) + 1e-15:
            log.append((d, sorted(conf)))
            S -= conf; S.add(d); changed += 1
    moves += changed
    if not changed: break
assert all(a * b // gcd(a, b) > x for a in S for b in S if a < b) if x <= 3000 else True
print(f"x={x}: S2 {start:.4f} -> after merges {(1 - sum(1 / a for a in S)) * L:.4f}  ({moves} moves)")

if "--log" in sys.argv:
    from collections import Counter
    kinds = Counter()
    for d, conf in log:
        allmult = all(b % d == 0 for b in conf)
        ks = tuple(b // d for b in conf) if allmult else None
        kinds[(ks if ks else "not all multiples")] += 1
    for k, v in kinds.most_common(15):
        print(v, k)
    nm = [(d, conf) for d, conf in log if not all(b % d == 0 for b in conf)]
    print("non-multiple examples:", [(d, round(x / d, 2), conf[:6]) for d, conf in nm[:10]])
    import numpy as np
    r = np.array([x / d for d, _ in log])
    print("x/d quantiles:", np.quantile(r, [0, .25, .5, .75, 1]).round(2))

if "--detail" in sys.argv:
    for d, conf in log:
        if all(b % d == 0 for b in conf):
            ks = tuple(b // d for b in conf)
            if ks != (2, 3):
                print(ks, "d=%d x/d=%.2f d%%2=%d d%%3=%d P-=%d F(d)=%d F/x=%.2f" % (d, x / d, d % 2, d % 3, spf[d], F[d], F[d] / x))

if "--gain" in sys.argv:
    from collections import defaultdict
    gk = defaultdict(float); ck = defaultdict(int)
    for d, conf in log:
        allmult = all(b % d == 0 for b in conf)
        key = tuple(b // d for b in conf) if allmult else "non-multiple"
        gk[key] += 1 / d - sum(1 / b for b in conf); ck[key] += 1
    tot = sum(gk.values())
    print(f"total merge gain * log x = {tot * L:.4f}")
    for k in sorted(gk, key=lambda k: -gk[k])[:12]:
        print(f"  {gk[k] * L:.4f}  ({ck[k]} moves)  {k}")

if "--range23" in sys.argv:
    from collections import defaultdict
    g = defaultdict(float); c = defaultdict(int)
    for d, conf in log:
        if all(b % d == 0 for b in conf) and tuple(b // d for b in conf) == (2, 3):
            r = x / d
            key = ("(3,4]" if r <= 4 else "(4,5]" if r <= 5 else "(5,6]" if r <= 6 else ">6", "odd" if d % 2 else "even", "3|d" if d % 3 == 0 else "3∤d")
            g[key] += 1 / (6 * d); c[key] += 1
    for k in sorted(g, key=lambda k: -g[k]):
        print(f"  {g[k] * L:.4f} ({c[k]})  x/d in {k[0]}, {k[1]}, {k[2]}")

if "--even45" in sys.argv:
    from collections import Counter
    cnt = Counter(); ex = []
    for d, conf in log:
        if all(b % d == 0 for b in conf) and tuple(b // d for b in conf) == (2, 3) and d % 2 == 0 and 4 < x / d <= 5:
            b2 = (d & -d).bit_length() - 1; m = d >> b2
            key = (b2, "x/d<4.5" if x / d < 4.5 else "x/d>=4.5", "F(m)<=x" if F[m] <= x else "F(m)>x", "F(3m)<=x" if 3*m <= x and F[3*m] <= x else "F(3m)>x")
            cnt[key] += 1
            if len(ex) < 8: ex.append((d, round(x / d, 3), b2, m, F[m], F[3 * m] if 3 * m <= x else None))
    for k, v in cnt.most_common(): print(v, k)
    print(ex)

if "--types345" in sys.argv:
    from collections import defaultdict
    g = defaultdict(float); c = defaultdict(int); rng = defaultdict(list)
    for d, conf in log:
        if not all(b % d == 0 for b in conf): continue
        ks = tuple(b // d for b in conf)
        if ks in [(3, 4, 5), (3, 4, 5, 7)]:
            key = (ks, spf[d], "even" if d % 2 == 0 else "odd")
            g[key] += 1 / d - sum(1 / b for b in conf); c[key] += 1; rng[key].append(x / d)
    for k in sorted(g, key=lambda k: -g[k]):
        print(f"  {g[k] * L:.4f} ({c[k]})  {k}  x/d in [{min(rng[k]):.2f}, {max(rng[k]):.2f}]")
