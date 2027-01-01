"""Build SC lattice polygons of rational (2-bridge) knots as 4-plats, and identify
knot types by the Alexander polynomial of a generic projection.

    uv run --no-project --with sympy --with numpy python knot_tools.py build <name> <out.xyz>
    uv run --no-project --with sympy --with numpy python knot_tools.py alex <in.xyz>

Every prime knot with at most 7 crossings is 2-bridge.  A 2-bridge knot with
continued fraction [a1, a2, ..., ak] (k odd, ai > 0; an even-length
fraction [..., a] is rewritten [..., a-1, 1] because a last s1 block is undone by the cap) is the plat closure of the
4-braid  s2^a1 s1^-a2 s2^a3 ...  (Conway normal form).  The construction is only
trusted after the Alexander polynomial of the built polygon is checked against
the table below.
"""
import sys
import numpy as np
import sympy as sp

T = sp.symbols('t')

# Alexander polynomials (Rolfsen table), and Conway fractions used to build them
KNOTS = {
    '0_1': ([], 1),
    '3_1': ([3], T**2 - T + 1),
    '4_1': ([2, 1, 1], T**2 - 3*T + 1),
    '5_1': ([5], T**4 - T**3 + T**2 - T + 1),
    '5_2': ([3, 1, 1], 2*T**2 - 3*T + 2),
    '6_1': ([4, 1, 1], 2*T**2 - 5*T + 2),
    '6_2': ([3, 1, 2], T**4 - 3*T**3 + 3*T**2 - 3*T + 1),
    '6_3': ([2, 1, 1, 1, 1], T**4 - 3*T**3 + 5*T**2 - 3*T + 1),
    '7_1': ([7], T**6 - T**5 + T**4 - T**3 + T**2 - T + 1),
    '7_2': ([5, 1, 1], 3*T**2 - 5*T + 3),
    '7_3': ([4, 2, 1], 2*T**4 - 3*T**3 + 3*T**2 - 3*T + 2),
    '7_4': ([3, 1, 3], 4*T**2 - 7*T + 4),
    '7_5': ([3, 2, 2], 2*T**4 - 4*T**3 + 5*T**2 - 4*T + 2),
    '7_6': ([2, 2, 1, 1, 1], T**4 - 5*T**3 + 7*T**2 - 5*T + 1),
    '7_7': ([2, 1, 1, 1, 2], T**4 - 5*T**3 + 9*T**2 - 5*T + 1),
    '8_1': ([6, 1, 1], 3*T**2 - 7*T + 3),
}
# 2橋でない結び目は3本の組ひもを閉じて作る（build_closed）。語は (生成元 j, 符号) の列
CLOSED = {
    '8_19': ([(0, +1), (1, +1)] * 4, T**6 - T**5 + T**3 - T + 1),   # T(3,4) = (s1 s2)^4
    # 8_20 は Alexander が 3_1#3_1 と同じなので、語の型は jones.py の Jones 多項式でも確かめた（1/1）
    '8_20': ([(0, +1)] * 3 + [(1, -1)] + [(0, -1)] * 3 + [(1, -1)], T**4 - 2*T**3 + 3*T**2 - 2*T + 1),
    '8_21': ([(0, +1)] * 3 + [(1, +1)] + [(0, -1)] * 2 + [(1, +1)] * 2, T**4 - 4*T**3 + 5*T**2 - 4*T + 1),
}


def normalize(p):
    """Alexander polynomial up to units +-t^k, as a tuple of integer coefficients."""
    p = sp.Poly(sp.expand(p), T)
    c = p.all_coeffs()
    while c and c[-1] == 0:
        c = c[:-1]
    if not c:
        return (0,)
    if c[0] < 0:
        c = [-x for x in c]
    return tuple(int(x) for x in c)


# ---------------- construction ----------------

def braid_word(cf):
    """Conway normal form -> list of (generator j in {0,1,2}, sign)."""
    w = []
    for i, a in enumerate(cf):
        if i % 2 == 0:
            w += [(1, +1)] * a      # s2 : slots 1,2
        else:
            w += [(0, -1)] * a      # s1^-1 : slots 0,1
    return w


def build_plat(word, nslot=4, closure='plat'):
    """Return list of lattice points of a closed polygon (or raise if a link).
    closure='plat' caps slots (0,1),(2,3) at both ends; closure='braid' returns every slot m
    from the right end to the left end through nested loops above the strands (y > 2*(nslot-1)) in z=0."""
    edges = {}

    def add(path):
        for a, b in zip(path, path[1:]):
            a, b = tuple(a), tuple(b)
            assert sum(abs(p - q) for p, q in zip(a, b)) == 1, (a, b)
            edges.setdefault(a, []).append(b)
            edges.setdefault(b, []).append(a)

    L = 4
    for k, (j, s) in enumerate(word):
        x0 = k * L
        ya, yb = 2 * j, 2 * j + 2
        # strand A: slot j -> slot j+1, at z=0
        add([(x0, ya, 0), (x0 + 1, ya, 0), (x0 + 2, ya, 0), (x0 + 2, ya + 1, 0), (x0 + 2, yb, 0),
             (x0 + 3, yb, 0), (x0 + 4, yb, 0)])
        # strand B: slot j+1 -> slot j, at z=s (over if s=+1)
        add([(x0, yb, 0), (x0 + 1, yb, 0), (x0 + 1, yb, s), (x0 + 2, yb, s), (x0 + 2, ya + 1, s),
             (x0 + 2, ya, s), (x0 + 3, ya, s), (x0 + 3, ya, 0), (x0 + 4, ya, 0)])
        for m in range(nslot):
            if m != j and m != j + 1:
                add([(x0 + i, 2 * m, 0) for i in range(L + 1)])
    X = len(word) * L
    if closure == 'braid':
        top = 2 * (nslot - 1)
        for m in range(nslot):
            e = nslot - m            # slot 0 は一番外の輪
            y0, yh = 2 * m, top + e
            add([(X + i, y0, 0) for i in range(e + 1)] + [(X + e, y, 0) for y in range(y0 + 1, yh + 1)]
                + [(x, yh, 0) for x in range(X + e - 1, -e - 1, -1)] + [(-e, y, 0) for y in range(yh - 1, y0 - 1, -1)]
                + [(x, y0, 0) for x in range(-e + 1, 1)])
    for (a, b) in ([(0, 1), (2, 3)] if closure == 'plat' else []):
        ya, yb = 2 * a, 2 * b
        add([(0, ya, 0), (-1, ya, 0)] + [(-1, y, 0) for y in range(ya + 1, yb)] + [(-1, yb, 0), (0, yb, 0)])
        add([(X, ya, 0), (X + 1, ya, 0)] + [(X + 1, y, 0) for y in range(ya + 1, yb)] + [(X + 1, yb, 0), (X, yb, 0)])
    for v, nb in edges.items():
        if len(nb) != 2:
            raise ValueError(f'vertex {v} has degree {len(nb)}')
    start = next(iter(edges))
    poly = [start]
    prev, cur = None, start
    while True:
        nxt = edges[cur][0] if edges[cur][0] != prev else edges[cur][1]
        if nxt == start:
            break
        poly.append(nxt)
        prev, cur = cur, nxt
    if len(poly) != len(edges):
        raise ValueError(f'link: component of {len(poly)} of {len(edges)} vertices')
    return poly


# ---------------- identification ----------------

def alexander(poly, direction=(0.0137, 0.0291, 1.0)):
    P = np.array(poly, dtype=float)
    n = len(P)
    d = np.array(direction)
    d /= np.linalg.norm(d)
    e1 = np.cross(d, [1.0, 0.0, 0.0]); e1 /= np.linalg.norm(e1)
    e2 = np.cross(d, e1)
    Q = np.stack([P @ e1, P @ e2], axis=1)
    h = P @ d
    crossings = []   # (under seg i, param along i, over seg j, sign)
    for i in range(n):
        a, b = Q[i], Q[(i + 1) % n]
        for j in range(n):
            if abs(i - j) <= 1 or {i, j} == {0, n - 1}:
                continue
            c, e = Q[j], Q[(j + 1) % n]
            r, s_ = b - a, e - c
            den = r[0] * s_[1] - r[1] * s_[0]
            if abs(den) < 1e-12:
                continue
            u = ((c - a)[0] * s_[1] - (c - a)[1] * s_[0]) / den
            v = ((c - a)[0] * r[1] - (c - a)[1] * r[0]) / den
            if not (0 < u < 1 and 0 < v < 1):
                continue
            hi = h[i] + u * (h[(i + 1) % n] - h[i])
            hj = h[j] + v * (h[(j + 1) % n] - h[j])
            if hi < hj:  # segment i is under
                sign = 1 if (r[0] * s_[1] - r[1] * s_[0]) > 0 else -1
                crossings.append((i, u, j, v, sign))
    if not crossings:
        return 1
    # undercrossing points in traversal order split the curve into arcs
    unders = sorted([(i + u, k) for k, (i, u, j, v, s) in enumerate(crossings)])
    m = len(unders)
    pos_of = {k: idx for idx, (_, k) in enumerate(unders)}
    # arc idx runs from undercrossing idx to undercrossing idx+1
    under_pos = [p for p, _ in unders]

    def arc_at(param):
        # arc containing curve parameter param (not at an undercrossing)
        idx = np.searchsorted(under_pos, param) - 1
        return idx % m

    M = sp.zeros(m, m)
    for k, (i, u, j, v, s) in enumerate(crossings):
        idx = pos_of[k]
        a_in = (idx - 1) % m   # arc arriving at this undercrossing
        a_out = idx            # arc leaving
        a_over = arc_at(j + v)
        M[k, a_over] += 1 - T
        if s > 0:
            M[k, a_in] += T
            M[k, a_out] += -1
        else:
            M[k, a_in] += -1
            M[k, a_out] += T
    minor = M[1:, 1:]
    return sp.factor(minor.det(method='berkowitz'))


def identify(poly):
    a = normalize(alexander(poly))
    hits = [k for k, (_, p) in list(KNOTS.items()) + list(CLOSED.items()) if normalize(p) == a]
    return a, hits


def write_xyz(poly, fn):
    with open(fn, 'w') as f:
        for p in poly:
            f.write('%d %d %d\n' % p)


def read_xyz(fn):
    return [tuple(int(x) for x in l.split()) for l in open(fn) if l.strip()]


if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'build':
        name, out = sys.argv[2], sys.argv[3]
        poly = build_plat(CLOSED[name][0], nslot=3, closure='braid') if name in CLOSED else build_plat(braid_word(KNOTS[name][0]))
        a, hits = identify(poly)
        print(name, 'length', len(poly), 'alexander', a, 'matches', hits)
        if name not in hits:
            sys.exit(f'built polygon is not {name}')
        write_xyz(poly, out)
    elif cmd == 'alex':
        poly = read_xyz(sys.argv[2])
        print(len(poly), *identify(poly))
    elif cmd == 'all':
        for name in KNOTS:
            if name == '0_1':
                continue
            try:
                poly = build_plat(braid_word(KNOTS[name][0]))
                print(name, len(poly), identify(poly))
            except ValueError as ex:
                print(name, 'error', ex)
