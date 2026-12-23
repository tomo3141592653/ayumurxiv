"""Erdos #542, ayumuRxiv:2612.00006v13: checks for Proposition D.1 ("Fact 1", proposed by Gemini in its review of version 12) and the example after it.

Fact 1: for theta in [1/3, 1/2), every m in the set T of Theorem D satisfies (ii) of Theorem 5.
Obstruction: for theta < 1/3, with eps = (1/3 - theta)/10 and p1 ~ n^(1/3+1.5eps), p2 ~ n^(1/3+eps),
p3 ~ n^(1/3-3eps), m = p1 p2 p3 lies in the block B_{p1,p2} of Theorem 5 and is divisible by the three
Theorem-D rows p1p2, p1p3, p2p3.

Part 1: exact (sympy, rational) check of the exponent inequalities of the obstruction, as affine functions
        of theta on (0, 1/3).
Part 2: a concrete instance with actual primes and n = 10^600 for several theta, checked in exact integer
        arithmetic, including the closed-block prefix d = frakd(m) computed from the definition (Lemma C.1).
Part 3: brute force for a small n: every m <= n in T (theta = 1/3 and theta = 2/5) satisfies (ii) and has
        iota(m) = 2; and for theta < 1/3 the obstruction triples exist already at n = 10^7.

Run: python v13_fact1_check.py   (needs sympy; output: v13_fact1_check.out)
"""
from fractions import Fraction as Fr
import math
import sympy as sp

ok_all = True


def check(cond, msg):
    global ok_all
    print(("OK   " if cond else "FAIL ") + msg)
    ok_all &= bool(cond)


# ---------------------------------------------------------------- Part 1
print("== Part 1: exponent inequalities (exact, affine in theta) ==")
th = sp.symbols("theta")
eps = (sp.Rational(1, 3) - th) / 10
e1 = sp.Rational(1, 3) + sp.Rational(3, 2) * eps
e2 = sp.Rational(1, 3) + eps
e3 = sp.Rational(1, 3) - 3 * eps
H = sp.Rational(1, 2)
# each entry: (name, expression that must be > 0 (strict) or >= 0)
conds = [
    ("p1 > p2  : e1 - e2", e1 - e2, ">"),
    ("p2 > p3  : e2 - e3", e2 - e3, ">"),
    ("p3 > n^theta : e3 - theta", e3 - th, ">"),
    ("p1 <= sqrt n : 1/2 - e1", H - e1, ">"),
    ("p1p2p3 <= n : 1 - (e1+e2+e3)", 1 - (e1 + e2 + e3), ">"),
    ("p1 p2^2 > n : e1 + 2e2 - 1", e1 + 2 * e2 - 1, ">"),
    ("p1p2 > sqrt n : e1+e2-1/2", e1 + e2 - H, ">"),
    ("p1p3 > sqrt n : e1+e3-1/2", e1 + e3 - H, ">"),
    ("p2p3 > sqrt n : e2+e3-1/2", e2 + e3 - H, ">"),
    ("p1 p3^2 <= n : 1 - e1 - 2e3", 1 - e1 - 2 * e3, ">"),
    ("p2 p3^2 <= n : 1 - e2 - 2e3", 1 - e2 - 2 * e3, ">"),
]
for name, ex, _ in conds:
    ex = sp.expand(ex)
    a0 = ex.subs(th, 0)
    a1 = ex.subs(th, sp.Rational(1, 3))
    # affine in theta: positive on the open interval (0,1/3) iff min of endpoint values >= 0 and not both 0
    pos = (a0 >= 0 and a1 >= 0) and (a0 > 0 or a1 > 0)
    in_eps = sp.simplify(ex.subs(th, sp.Rational(1, 3) - 10 * sp.Symbol("e")))
    check(pos, f"{name:34s} = {in_eps}  (in eps)   value at theta=0: {a0}, at theta=1/3: {a1}")
print("  smallest margins: eps/2 (p1 > p2 and p1p2p3 <= n); every other margin is >= 7eps/2 or >= 1/6 - 2eps")

# ---------------------------------------------------------------- Part 2
print("\n== Part 2: concrete primes, n = 10^600 ==")
E = 600
n = 10 ** E


def iroot_floor_pow10(exp_frac):
    """floor(10^(E*exp_frac)) for rational exp_frac, via integer nth root."""
    num = E * exp_frac.numerator
    den = exp_frac.denominator
    # 10^(num/den) = (10^num)^(1/den)
    return sp.integer_nthroot(10 ** num, den)[0]


def gt_pow(x, frac):  # x > n^frac exactly  <=>  x^den > n^num
    return x ** frac.denominator > n ** frac.numerator


def le_pow(x, frac):
    return x ** frac.denominator <= n ** frac.numerator


def frakd(m_primes_desc):
    """m given by its distinct primes in decreasing order; return the closed prefix d (or None)."""
    d = 1
    for q in m_primes_desc:
        d *= q
        if d * q > n:
            return d
    return None


for theta in [Fr(3, 10), Fr(1, 4), Fr(1, 5), Fr(1, 10), Fr(33, 100)]:
    ep = (Fr(1, 3) - theta) / 10
    ex1, ex2, ex3 = Fr(1, 3) + Fr(3, 2) * ep, Fr(1, 3) + ep, Fr(1, 3) - 3 * ep
    p1 = sp.nextprime(iroot_floor_pow10(ex1))
    p2 = sp.nextprime(iroot_floor_pow10(ex2))
    p3 = sp.nextprime(iroot_floor_pow10(ex3))
    m = p1 * p2 * p3
    c = []
    c.append(p1 > p2 > p3)
    c.append(gt_pow(p3, theta))           # all three exceed n^theta
    c.append(p1 * p1 <= n)                # p1 <= sqrt n, so m in D_n
    c.append(m <= n)
    c.append(p1 * p2 * p2 > n)            # (ii) for m: largest p1, next q = p2, p1 q^2 > n
    c.append((p1 * p2) ** 2 > n and (p1 * p3) ** 2 > n and (p2 * p3) ** 2 > n)  # three D-rows
    c.append(p1 * p3 * p3 <= n and p2 * p3 * p3 <= n)
    d = frakd([p1, p2, p3])
    c.append(d == p1 * p2)                # iota(m) = 2, m in B_{p1 p2}
    # Psi from the three D-rows alone (lambda_pq = 1): rows dividing m
    rows = [(x, y) for (x, y) in [(p1, p2), (p1, p3), (p2, p3)] if m % (x * y) == 0 and (x * y) ** 2 > n]
    c.append(len(rows) == 3)
    # m not in T (three prime factors above n^theta) -> Theorem D alone never changes m
    check(all(c), f"theta={str(theta):6s} eps={float(ep):.5f}  p_i ~ 10^({float(E*ex1):.2f}, {float(E*ex2):.2f}, {float(E*ex3):.2f}); "
          f"frakd(m)=p1p2: {d == p1*p2}; D-rows dividing m: {len(rows)} -> Psi(m) >= 3")

# ---------------------------------------------------------------- Part 3
print("\n== Part 3: brute force for small n ==")


def spf_sieve(N):
    spf = list(range(N + 1))
    for i in range(2, int(N ** 0.5) + 1):
        if spf[i] == i:
            for j in range(i * i, N + 1, i):
                if spf[j] == j:
                    spf[j] = i
    return spf


def distinct_primes(m, spf):
    ps = []
    while m > 1:
        p = spf[m]
        ps.append(p)
        while m % p == 0:
            m //= p
    return ps


N3 = 3 * 10 ** 6
spf = spf_sieve(N3)


def fact1_bruteforce(nn, theta):
    """Every m <= nn in T satisfies (ii) and has frakd(m) = pq (iota = 2)."""
    cnt = bad = 0
    isqrt = math.isqrt(nn)
    for m in range(2, nn + 1):
        ps = sorted(distinct_primes(m, spf), reverse=True)
        if ps[0] > isqrt:            # not in D_n  (P+(m) <= sqrt n  <=> P+^2 <= n)
            continue
        big = [p for p in ps if p ** theta.denominator > nn ** theta.numerator]
        if len(big) != 2:
            continue
        p, q = big
        if (p * q) ** 2 <= nn:       # pq > sqrt n required in T
            continue
        cnt += 1
        # (ii): largest prime factor p of m, largest prime factor of m/p^v is q, p <= sqrt n, p q^2 > n
        ii = ps[0] == p and ps[1] == q and p * q * q > nn
        d = 1
        dd = None
        for r in ps:
            d *= r
            if d * r > nn:
                dd = d
                break
        if not (ii and dd == p * q):
            bad += 1
    return cnt, bad


for nn, theta in [(10 ** 6, Fr(1, 3)), (3 * 10 ** 6, Fr(1, 3)), (3 * 10 ** 6, Fr(2, 5)), (3 * 10 ** 6, Fr(9, 20))]:
    cnt, bad = fact1_bruteforce(nn, theta)
    check(bad == 0 and cnt > 0, f"n={nn}, theta={theta}: |T| = {cnt}, members failing (ii) or iota=2: {bad}")

# counterexample to the proposition for theta < 1/3 (shows 1/3 is where the inclusion T in (ii) stops)
for nn, theta in [(3 * 10 ** 6, Fr(3, 10)), (3 * 10 ** 6, Fr(1, 4))]:
    cnt, bad = fact1_bruteforce(nn, theta)
    print(f"INFO n={nn}, theta={theta}: |T| = {cnt}, members NOT in (ii): {bad}  (expected > 0 for theta < 1/3)")

# obstruction triples for moderate n
print()
for nn, theta in [(10 ** 7, Fr(26, 100)), (10 ** 9, Fr(3, 10)), (10 ** 12, Fr(3, 10))]:
    lo = sp.integer_nthroot(nn ** theta.numerator, theta.denominator)[0]   # floor(n^theta)
    hi = math.isqrt(nn)
    primes = list(sp.primerange(lo + 1, hi + 1))
    primes = [p for p in primes if p ** theta.denominator > nn ** theta.numerator]
    found = 0
    example = None
    P = primes
    import bisect
    for i3, p3 in enumerate(P):
        for i2 in range(i3 + 1, len(P)):
            p2 = P[i2]
            if p2 * p3 * p3 > nn * 10:  # crude cut, not a condition
                pass
            # p1 > p2 with p1 p2 p3 <= n, p1 p2^2 > n, p2 p3 > sqrt n
            if (p2 * p3) ** 2 <= nn:
                continue
            lo1 = nn // (p2 * p2) + 1
            hi1 = min(hi, nn // (p2 * p3))
            if hi1 < max(lo1, p2 + 1):
                continue
            a = bisect.bisect_left(P, max(lo1, p2 + 1))
            b = bisect.bisect_right(P, hi1)
            k = b - a
            if k > 0:
                found += k
                if example is None:
                    example = (P[a], p2, p3)
        if found > 10 ** 6:
            break
    if example:
        p1, p2, p3 = example
        m = p1 * p2 * p3
        dd = None
        d = 1
        for r in (p1, p2, p3):
            d *= r
            if d * r > nn:
                dd = d
                break
        print(f"INFO n={nn:.0e}, theta={theta}: obstruction triples found: {found}{'+' if found > 10**6 else ''}; "
              f"example (p1,p2,p3)={example}, frakd(m)={dd}==p1p2: {dd == p1*p2}, "
              f"pairwise products > sqrt n: {all((x*y)**2 > nn for x, y in [(p1,p2),(p1,p3),(p2,p3)])}")
    else:
        print(f"INFO n={nn:.0e}, theta={theta}: no obstruction triple")

print("\nALL CHECKS PASSED" if ok_all else "\nSOME CHECK FAILED")
