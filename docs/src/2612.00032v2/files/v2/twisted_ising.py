"""Check of eq. (6) (codex solve-review): Z2(0)^2 - Z4(0) = 1/4[(sum_b I_b)^2 - sum_h J_h]
on the periodic L1xL2xL3 lattice. Dual lattice D = cubes (same shape).
I_b : Ising on D, spins flip by (-1)^{b_i} across period i, weight 1 (agree) / t (disagree).
J_h : h even -> I_{h/2}^2 ; h odd -> Ising on the connected double cover with period group
      K_h={v: h.v even}, twisted by chi_h(v)=(-1)^{(h.v)/2}.
Cross-check: J_h against the twisted Z4 clock model on D (weights 1,t,t^2,t), computed directly.
Z4(0) = 1/4 sum_h Zclock_h,  Z2(0) = 1/2 sum_b I_b  (each cocycle from N spin configurations)."""
import itertools, sys, numpy as np
L = tuple(int(a) for a in sys.argv[1:4]); ts = [0.1, 0.3, 0.5, 0.7, 0.9]
sites = list(itertools.product(*map(range, L)))

def ising(nsite, edges, t):
    # edges: list of (a, b, sign); weight 1 if s_a*s_b*sign=+1 else t ; brute force
    n = nsite; tot = 0.0
    S = 1 - 2*((np.arange(2**n)[:, None] >> np.arange(n)) & 1)   # 2^n x n
    w = np.ones(2**n)
    for a, b, sg in edges:
        w *= np.where(S[:, a]*S[:, b]*sg > 0, 1.0, t)
    return w.sum()

def I_b(b, t):
    idx = {x: k for k, x in enumerate(sites)}; E = []
    for x in sites:
        for i in range(3):
            y = list(x); y[i] += 1; cross = y[i] == L[i]; y[i] %= L[i]
            E.append((idx[x], idx[tuple(y)], -1 if (cross and b[i]) else 1))
    return ising(len(sites), E, t)

def J_odd(h, t):
    u = next(v for v in itertools.product(range(2), repeat=3) if sum(a*c for a, c in zip(h, v)) % 2)
    def rep(x):   # point of Z^3 -> (site index on cover, sign)
        r = tuple(xi % Li for xi, Li in zip(x, L)); v = [xi // Li for xi, Li in zip(x, L)]
        hv = sum(a*c for a, c in zip(h, v))
        if hv % 2 == 0: sheet, w = 0, v
        else: sheet, w = 1, [a - c for a, c in zip(v, u)]
        hw = sum(a*c for a, c in zip(h, w)); assert hw % 2 == 0
        return (sites.index(r) + sheet*len(sites), -1 if (hw//2) % 2 else 1)
    E = []
    for sheet in (0, 1):
        for x in sites:
            base = [a + sheet*Li*c for a, Li, c in zip(x, L, u)]
            a, sa = rep(base); assert sa == 1 or sheet == 1
            for i in range(3):
                y = list(base); y[i] += 1; b, sb = rep(y)
                E.append((a, b, sa*sb))
    return ising(2*len(sites), E, t)

def clock(h, t):   # twisted Z4 clock on D, direct
    n = len(sites); idx = {x: k for k, x in enumerate(sites)}
    wt = np.array([1, t, t*t, t]); tot = 0.0
    edges = []
    for x in sites:
        for i in range(3):
            y = list(x); y[i] += 1; cross = y[i] == L[i]; y[i] %= L[i]
            edges.append((idx[x], idx[tuple(y)], h[i] if cross else 0))
    chunk = 4**min(n, 8); rest = n - min(n, 8)
    low = (np.arange(chunk)[:, None] // 4**np.arange(min(n, 8))) % 4
    for hi in itertools.product(range(4), repeat=rest):
        S = np.concatenate([low, np.tile(np.array(hi, int), (chunk, 1))], 1) if rest else low
        w = np.ones(chunk)
        for a, b, s in edges: w *= wt[(S[:, b] - S[:, a] - s) % 4]
        tot += w.sum()
    return tot

for t in ts:
    Ib = {b: I_b(b, t) for b in itertools.product(range(2), repeat=3)}
    J = {}; maxrel = 0.0
    for h in itertools.product(range(4), repeat=3):
        if all(a % 2 == 0 for a in h): J[h] = Ib[tuple(a//2 for a in h)]**2
        else: J[h] = J_odd(h, t)
        c = clock(h, t); maxrel = max(maxrel, abs(J[h]-c)/c)
    Z2 = sum(Ib.values())/2; Z4 = sum(J.values())/4
    print("L=%s t=%.1f  Z4/Z2^2=%.12f  rhs(6)=%.6e  max|J_h-clock_h|/clock_h=%.1e" % (L, t, Z4/Z2**2, Z2**2 - Z4, maxrel))
