"""Checks for Lemma 1 (finite N) and Lemma 3 (dimension of odd-spin singlets).

(1) 2 - C^2 = -3 (log W)''/((log W)')^2 with W the SU(N) circular loop
      W = (1/N) L^1_{N-1}(-lambda/4N) exp[(lambda/8N)(1 - 1/N)],
    compared with the closed form 2 - 3072/(lambda+48)^2 of arXiv:1806.01862, eq. (3.9), for SU(2), with its value
    (N^2-2)/(N^2-1) at lambda = 0, eq. (3.10), and with the planar formula 3 I_1 I_3/I_2^2 - 1 at large N.
(2) Enumeration of the unitary multiplets of osp(4*|4) (arXiv:2009.06650, Table 8) with small labels: the lowest
    dimension of an SO(5)-singlet component of odd spin, from the product of the primary with the exterior powers of
    the eight supercharges Q in (spin 1/2) x (4).  No null states are removed, so the minimum is a lower bound.
"""
import itertools
from collections import Counter
import mpmath as mp

mp.mp.dps = 30


def C2(N, lam):
    x = lam / (4 * N)
    c = [mp.binomial(N, N - 1 - k) / mp.factorial(k) for k in range(N)]       # L^1_{N-1}(-x) = sum c_k x^k
    p = [mp.fsum(c[k] * mp.ff(k, d) * x ** (k - d) for k in range(d, N)) / (4 * mp.mpf(N)) ** d for d in range(3)]
    l1 = p[1] / p[0] + (1 - mp.mpf(1) / N) / (8 * N)
    l2 = p[2] / p[0] - (p[1] / p[0]) ** 2
    return 2 + 3 * l2 / l1**2


print("(1) SU(2) against 2 - 3072/(lambda+48)^2")
for lam in map(mp.mpf, ("0.1", "5", "300")):
    print("  ", mp.nstr(lam, 5), mp.nstr(C2(2, lam), 15), mp.nstr(2 - 3072 / (lam + 48) ** 2, 15))
print("    lambda = 0 against (N^2-2)/(N^2-1)")
for N in (2, 3, 7):
    print("  ", N, mp.nstr(C2(N, mp.mpf(0)), 15), mp.nstr(mp.mpf(N * N - 2) / (N * N - 1), 15))
print("    N = 100 against the planar formula")
for lam in map(mp.mpf, (1, 40, 300)):
    x = mp.sqrt(lam)
    print("  ", mp.nstr(lam, 5), mp.nstr(C2(100, lam), 10), mp.nstr(3 * mp.besseli(1, x) * mp.besseli(3, x) / mp.besseli(2, x) ** 2 - 1, 10))
print("    largest C^2 for N = 2..12, lambda = 10^-2..10^4:",
      mp.nstr(max(C2(N, mp.mpf(10) ** (mp.mpf(e) / 2)) for N in range(2, 13) for e in range(-4, 9)), 12))

# (2) weights: (2m, a, b) with a, b the so(5) weights doubled; the 4 has weights (+-1, +-1)
Q = [(s, a, b) for s in (1, -1) for a, b in itertools.product((1, -1), repeat=2)]
LEVEL = []
for n in range(9):
    LEVEL.append(Counter(tuple(map(sum, zip(*c))) if c else (0, 0, 0) for c in itertools.combinations(Q, n)))


def weyl(l1, l2):
    """Weyl numerator of so(5) in doubled weights; highest weight (l1, l2) doubled, rho = (3, 1)."""
    out = Counter()
    a, b = l1 + 3, l2 + 1
    for (u, v), sg in (((a, b), 1), ((b, a), -1)):
        for su, sv in itertools.product((1, -1), repeat=2):
            out[(su * u, sv * v)] += sg * su * sv
    return out


def singlets(R1, R2, twoj, n):
    """Multiplicity by spin of so(5) singlets at level n of the module over the primary [R1,R2], spin twoj/2."""
    num = weyl(R1 + 2 * R2, R1)
    mult = Counter()
    for (s, a, b), m in LEVEL[n].items():
        c = num.get((3 - a, 1 - b), 0) * m          # coefficient of the dominant singlet term after multiplication
        if c:
            mult[s] += c
    spin = Counter()                                  # same for su(2)
    for s, m in mult.items():
        spin[s + twoj] += m
        spin[s - twoj - 2] -= m
    return {k: v for k, v in spin.items() if k >= 0 and v}


print("(2) lowest dimension of an odd-spin SO(5) singlet, by primary (threshold dimension used)")
best = {}
for R1, R2, twoj in itertools.product(range(5), range(5), range(9)):
    bounds = [("A/L", R1 + R2 + mp.mpf(twoj) / 2 + 1)]
    if twoj == 0 and R1 + R2 > 0:
        bounds.append(("B", mp.mpf(R1 + R2)))
    for kind, D0 in bounds:
        dims = [D0 + mp.mpf(n) / 2 for n in range(9) for k in singlets(R1, R2, twoj, n) if k % 4 == 2]
        if dims:
            best[(kind, R1, R2, twoj)] = min(dims)
m = min(best.values())
print("   minimum over labels R1, R2 <= 4, spin <= 4:", m, " reached by (type, R1, R2, 2j):", [k for k, v in best.items() if v == m])
