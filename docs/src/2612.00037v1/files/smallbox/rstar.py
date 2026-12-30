"""Bracket the threshold r_* (supremum of plane couplings r with a violation D<0) for one box, rigorously.

lower: a rational point (z,w), 0<z,w<1, with P_{i,j,S}(z,w) < 0 exactly; then r = log w / log z < r_*... (r_* >= that r).
upper: for r >= c every P>0 on 0<z<1 (U_c bound and the G_m test of rstar_upper.py).
Z(A) = sum_k c_k(z) w^k from vertical.allZ with plane weight y^BIG (as in allr0_layers.py).
usage: python rstar.py Lx Ly D
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))   # vertical.py, all_r.py, cert.py are from ayumuRxiv:2612.00034v2
from fractions import Fraction as Fr
from math import comb, floor, log
import mpmath as mp
from flint import fmpz_poly, fmpq_poly, fmpq
import vertical
ZERO = fmpz_poly([0]); BIG = int(os.environ.get("BIG", 2000))
Lx, Ly, D = map(int, sys.argv[1:4]); n = Lx * Ly; K = 4 * n
Zy, _ = vertical.allZ(Lx, Ly, D, f'{BIG}/1')
Z = {A: [fmpz_poly([int(t) for t in p.coeffs()][k * BIG:(k + 1) * BIG]) for k in range(K + 1)] for A, p in Zy.items()}


def mul(p, q):
    o = [ZERO] * (2 * K + 1)
    for i, s in enumerate(p):
        for j, t in enumerate(q):
            if s != 0 and t != 0:
                o[i + j] = o[i + j] + s * t
    return o


triples = []; QD = {}
for i in range(n):
    for j in range(i + 1, n):
        for S in range(2**n):
            if not (S >> i & 1 or S >> j & 1):
                P = [s - t for s, t in zip(mul(Z[S | 1 << i | 1 << j], Z[S]), mul(Z[S | 1 << i], Z[S | 1 << j]))]
                while P and P[-1] == 0:
                    P.pop()
                triples.append(((i, j, S), P))
                QD[id(P)] = mul(Z[S | 1 << i], Z[S | 1 << j])


def U_of(c, B=10**17):
    a = c; U = fmpq_poly([1]); om = fmpq_poly([1, -1])
    for j in range(1, 31):
        U -= fmpq_poly([fmpq(floor(B * a), B)]) * om**j
        a = a * (j - c) / (j + 1)
    return U


def descartes_pos(g, lo, hi, depth=0, maxd=16):
    h = g(fmpq_poly([fmpq(lo.numerator, lo.denominator), fmpq((hi - lo).numerator, (hi - lo).denominator)])).numer()
    q = [int(t) for t in fmpz_poly([int(t) for t in h.coeffs()][::-1])(fmpz_poly([1, 1])).coeffs()]
    if all(t >= 0 for t in q) and any(t > 0 for t in q):
        return True
    if all(t <= 0 for t in q) or depth >= maxd:
        return False
    m = (lo + hi) / 2
    return descartes_pos(g, lo, m, depth + 1, maxd) and g(fmpq(m.numerator, m.denominator)) > 0 and descartes_pos(g, m, hi, depth + 1, maxd)


def proved_above(c, only=None):
    """list of triples NOT proved positive for all r>=c"""
    U = U_of(c); Up = [fmpq_poly([1])]
    for _ in range(2 * K + 1):
        Up.append(Up[-1] * U)
    bad = []
    for key, P in triples:
        if only is not None and key not in only:
            continue
        l = next(k for k, p in enumerate(P) if p != 0); h = len(P) - 1
        G = [sum((fmpq_poly(P[t]) * comb(h - t, m) * Up[t - l] for t in range(l, h - m + 1)), fmpq_poly([0])) for m in range(h - l + 1)]
        G = [g for g in G if g != 0]
        if not G or not all(descartes_pos(g, Fr(0), Fr(1)) for g in G):
            bad.append(key)
    return bad


mp.mp.dps = 60   # enough for z<=0.98 in the ratio (cancellation was the problem only near z=1 for P itself)
_cache = {}
def Pval(P, z, w):
    key = id(P)
    if key not in _cache:
        _cache[key] = [(k, [mp.mpf(int(t)) for t in p.coeffs()][::-1]) for k, p in enumerate(P) if p != 0]
    return sum((mp.polyval(co, z) * w**k for k, co in _cache[key]), mp.mpf(0))


def ratio(P, z, w):
    """P / (Z(Si) Z(Sj)) = Z(Sij)Z(S)/(Z(Si)Z(Sj)) - 1: P itself tends to 0 at z=1 and its minimum is at the wrong place"""
    return Pval(P, z, w) / Pval(QD[id(P)], z, w)


def _ternary(P, r, lo, hi, it=70):
    for _ in range(it):
        m1, m2 = lo + (hi - lo) / 3, hi - (hi - lo) / 3
        if ratio(P, m1, m1**r) < ratio(P, m2, m2**r): hi = m2
        else: lo = m1
    z = (lo + hi) / 2
    return ratio(P, z, z**r), z


def local_mins(P, r, n=1200):
    """all local minima of the ratio on a fine grid of 0.001 <= z <= 0.98, each refined by ternary search.
    The violating dip can be ~1e-4 wide and 1e-11 deep, while the ratio also tends to 0 at z -> 0: a coarse
    grid and a global minimum miss it."""
    zs = [mp.mpf('0.001') + (mp.mpf('0.899') * k) / n for k in range(n + 1)]   # z<=0.9: above it 60 digits give false dips
    v = [ratio(P, z, z**r) for z in zs]
    h = zs[1] - zs[0]
    return [_ternary(P, r, zs[k] - h, zs[k] + h) for k in range(1, n) if v[k] <= v[k - 1] and v[k] <= v[k + 1]]


def exact_sign(P, zq, wq):
    v = sum((sum((Fr(int(cc)) * zq**i for i, cc in enumerate(p.coeffs())), Fr(0)) * wq**kk for kk, p in enumerate(P) if p != 0), Fr(0))
    return (v > 0) - (v < 0)


def real_dips(P, r):
    """local minima with a negative ratio whose sign is confirmed exactly at a nearby rational point"""
    out = []
    for val, z in local_mins(P, r):
        if val >= 0:
            continue
        zq = Fr(int(z * 10**12), 10**12)
        wq = Fr(int((mp.mpf(zq.numerator) / zq.denominator) ** r * 10**50), 10**50)
        if exact_sign(P, zq, wq) < 0:
            out.append(z)
    return out


CEN = {}
def min_P(P, r):
    """min of the ratio over the dips found at small r (CEN), tracked: ternary in +-0.01 around each dip"""
    out = []
    for z0 in CEN[id(P)]:
        # the dip moves with r (0.545 at r~0 to 0.528 at r_* in 4x1): grid of step 0.001 over +-0.03, then ternary
        zs = [z0 + mp.mpf(k) / 1000 for k in range(-30, 31) if mp.mpf('0.0005') < z0 + mp.mpf(k) / 1000 < mp.mpf('0.98')]
        zb = min(zs, key=lambda t: ratio(P, t, t**r))
        out.append(_ternary(P, r, zb - mp.mpf('0.001'), zb + mp.mpf('0.001'), it=60))
    return min(out, key=lambda t: t[0]) if out else (mp.mpf(1), None)


cand = proved_above(Fr(1, 10**12))          # triples that may be negative somewhere
print(f"box {Lx}x{Ly}, {D} layer(s): {len(triples)} triples, not provable for all r>1e-12: {len(cand)} {cand}", flush=True)
best = None
for key, P in triples:
    if key not in cand:
        continue
    CEN[id(P)] = real_dips(P, mp.mpf('1e-12'))
    if not CEN[id(P)]:
        print("  no violation found near r=0 for", key, flush=True); continue
    print("   dips at r~0:", [mp.nstr(z, 8) for z in CEN[id(P)]], flush=True)
    lo, hi = mp.mpf(0), mp.mpf('0.6')
    for _ in range(36):
        mid = (lo + hi) / 2
        if min_P(P, mid)[0] < 0: lo = mid
        else: hi = mid
    z0 = min_P(P, lo)[1]
    print("  ", key, "numerical threshold", mp.nstr(lo, 12), "z", mp.nstr(z0, 12), flush=True)
    if best is None or lo > best[0]:
        best = (lo, z0, key, P)
r_num, z0, key, P = best
print("numerical r_* ~", mp.nstr(r_num, 12), "at z ~", mp.nstr(z0, 12), "triple", key, flush=True)
r_low = None
for back in ('1e-6', '1e-5', '1e-4', '1e-3', '1e-2'):
    r_try = r_num * (1 - mp.mpf(back)); z1 = min_P(P, r_try)[1]
    for digits in (8, 12, 16, 20):
        zq = Fr(int(z1 * 10**digits), 10**digits)
        wq = Fr(int((mp.mpf(zq.numerator) / zq.denominator) ** r_try * 10**(digits + 6)), 10**(digits + 6))
        val = sum((sum((Fr(int(c)) * zq**i for i, c in enumerate(p.coeffs())), Fr(0)) * wq**k for k, p in enumerate(P) if p != 0), Fr(0))
        if val < 0:
            r_low = log(wq) / log(zq); break
    if r_low is not None:
        print(f"lower: P{key}({zq}, {wq}) < 0 exactly; r = {r_low:.12g}", flush=True); break
for f in ('1.000001', '1.00001', '1.0001', '1.001', '1.01', '1.1', '1.5'):
    c = Fr(mp.nstr(r_num * mp.mpf(f), 12))
    b = proved_above(c)
    print(f"upper try c={float(c):.12g}: not proved {b}", flush=True)
    if not b:
        print(f"RESULT box {Lx}x{Ly} d={D}: {r_low} < r_* <= {float(c):.10g}")
        break


# ---- refine: rigorous bisection on c for the critical triples, exact negative points for the lower side ----
crit = proved_above(Fr(r_low)) if r_low is not None else []
lo_c, hi_c = Fr(r_low), c
lowpt = None
def exact_neg(P, r, zc):
    """search rational z near zc (fine grid) with P(z, w)<0, w = rational just above z^r (so log w/log z < r)"""
    for step in (Fr(1, 10**4), Fr(1, 10**5), Fr(1, 10**6)):
        for k in range(-30, 31):
            zq = Fr(round(zc * 10**9), 10**9) + k * step
            wq = Fr(int((mp.mpf(zq.numerator) / zq.denominator) ** r * 10**40) + 1, 10**40)
            val = sum((sum((Fr(int(cc)) * zq**i for i, cc in enumerate(p.coeffs())), Fr(0)) * wq**kk for kk, p in enumerate(P) if p != 0), Fr(0))
            if val < 0:
                return zq, wq
    return None
Pcrit = {k: P for k, P in triples if k in crit}
for it in range(40):
    mid = (lo_c + hi_c) / 2
    if proved_above(mid, only=crit):          # non-empty list = some triple not proved
        # try to show a real violation at r slightly below mid
        found = None
        for key, P in Pcrit.items():
            if id(P) not in CEN:
                CEN[id(P)] = real_dips(P, mp.mpf('1e-12'))
            zc = min_P(P, mp.mpf(mid.numerator) / mid.denominator)[1]
            if zc is None:
                continue
            e = exact_neg(P, mp.mpf(mid.numerator) / mid.denominator * (1 - mp.mpf(10)**-12), zc)
            if e:
                found = (key, e); break
        if found:
            lo_c = Fr(log(found[1][1]) / log(found[1][0])); lowpt = found
        else:
            print(f"  gap: c={float(mid):.15g} neither proved nor refuted; stop", flush=True); break
    else:
        hi_c = mid
    print(f"  [{float(lo_c):.15g}, {float(hi_c):.15g}]", flush=True)
    if hi_c - lo_c < Fr(1, 10**13):
        break
print(f"REFINED box {Lx}x{Ly} d={D}: {float(lo_c):.15g} < r_* <= {float(hi_c):.15g}; lower point {lowpt}")
