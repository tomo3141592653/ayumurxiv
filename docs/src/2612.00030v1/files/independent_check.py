"""A second implementation of the main numbers, written from the formulas of the paper and sharing no code with the
other scripts (numpy only; Bessel functions from their Fourier integral). About 4 minutes, most of it for the row M = 11 of (a).
(a) Theorem 3, restricted model: heights 0,1 above and 0,-1 below the plane; whole columns are transferred at once.
(b) Theorem 2 / Corollary 1: the limit from convolutions, and the six-height sum at finite couplings.
(c) Proposition 7: the four partition functions at large lambda and the count 2*2/(1*6).
(d) Theorem 1 for n = 1, 2, 3 by quadrature.   (e) Proposition 5 and the 27/32 example.
(f) Proposition 6: E(A) by direct minimisation in a small box.   (g) Proposition 8 on random graphs."""
import itertools, sys
import numpy as np

def bess(beta, mmax=40):
    """u_m = I_m(beta)/I_0(beta), m = 0..mmax, from the Fourier integral."""
    n = 4096 if beta < 1e4 else 1 << 16
    th = 2*np.pi*np.arange(n)/n
    f = np.exp(beta*(np.cos(th)-1))
    v = np.array([np.mean(f*np.cos(m*th)) for m in range(mmax+1)])
    return v/v[0]

# ---------- (a)
def region(w, M, length, has_I, has_J):
    """Rows 0..M-1; columns: I (w), strips (length), J (M). A&B = strips + right end T."""
    n = w+length+M
    def inside(r, c):
        strip = r < w or r >= M-w
        right = c >= n-w
        return strip or right or (has_I and c < w) or (has_J and c >= n-M)
    return [[inside(r, c) for r in range(M)] for c in range(n)]

def log_Z(columns, beta, q=3):
    u = bess(beta); H = len(columns[0])
    st = np.arange(1 << H); bits = (st[:, None] >> np.arange(H)) & 1
    padded = np.pad(bits, ((0, 0), (1, 1)))
    walls = np.abs(np.diff(padded, axis=1)).sum(1)          # flux between neighbours in a column, 0 outside
    g = u[1]**walls
    def hop(v):                                             # flux between neighbouring columns, both halves
        for ax in (0, 1):
            for r in range(H):
                sh = np.moveaxis(v, ax, 0).reshape(1 << (H-1-r), 2, 1 << r, 1 << H)
                a, b = sh[:, 0], sh[:, 1]
                new = np.stack((a+u[1]*b, u[1]*a+b), axis=1).reshape(1 << H, 1 << H)
                v = np.moveaxis(new, 0, ax)
        return v
    v = np.zeros((1 << H, 1 << H)); v[0, 0] = 1.0; lg = 0.0
    cache = {}
    for col in columns:
        key = tuple(col)
        if key not in cache:
            D = np.outer(g, g)
            for r in range(H):
                up, dn = bits[:, r][:, None], bits[:, r][None, :]   # s above = up, s below = -dn
                if col[r]:                                  # plane plaquette (flux up+dn-q) and the two next faces
                    D = D*u[np.abs(up+dn-q)]*u[1]**(up+dn)/u[1]**q
                else:
                    D = D*(up == 0)*(dn == 0)
            cache[key] = D
        v = hop(v)*cache[key]
        s = v.max(); v = v/s; lg += np.log(s)
    v = hop(v)
    return lg+np.log(v[0, 0])

def part_a():
    for w, M, length, beta in ((3, 9, 6, .5), (3, 9, 10, .5), (3, 9, 20, .46), (3, 9, 40, .46), (3, 11, 10, .5), (3, 9, 6, .7)):
        z = {(i, j): log_Z(region(w, M, length, i, j), beta) for i in (0, 1) for j in (0, 1)}
        print("(a) w=%d M=%d length=%d beta=%g: D = %.4f" % (w, M, length, beta, z[1, 1]+z[0, 0]-z[1, 0]-z[0, 1]), flush=True)

# ---------- (b)
S = 14; R = np.arange(-S, S+1)
def dual(beta): return bess(beta)[np.abs(R)]
def mat(beta): return bess(beta, 4*S+4)[np.abs(R[:, None]-R[None])]
def part_b():
    for bf, bh in ((.05, 1.5), (.3, 1.5), (.5, 2.)):
        K = np.arange(-40, 41); f = bess(bf, 90); h = bess(bh, 90); q = 1
        a, e = h[abs(K)]**2, f[abs(K)]**2
        b, g = h[abs(K)]*h[abs(K+q)], f[abs(K)]*f[abs(K+q)]
        ag, eb = np.convolve(a, g), np.convolve(e, b)
        lim = np.log((ag@eb)**2/((ag@ag)*(eb@eb)))
        out = []
        for bo, bp in ((1e4, 1e-5), (400., 1e-3)):
            o = dual(bo)**3
            v = np.einsum('i,ic,cj,j,i,c,j->icj', dual(bf), mat(bh), mat(bf), dual(bh), o, o, o)
            pv = bess(bp, 4*S+4)
            def Z(src):
                x = v
                for ax in range(3):
                    P = pv[np.abs(R[:, None]-R[None]-q*src[ax])]
                    x = np.moveaxis(np.tensordot(P, x, axes=(0, ax)), 0, ax)
                return (x*v).sum()
            out.append(np.log(Z((1, 1, 1))*Z((0, 1, 0))/(Z((1, 1, 0))*Z((0, 1, 1)))))
        print("(b) beta_f=%g beta_h=%g: limit %.2e, finite %.2e, %.2e" % (bf, bh, lim, *out), flush=True)

# ---------- (c)
def part_c():
    s = np.arange(-12, 13)
    def I(al, k1, k2, t, lam):
        x, y = s[:, None], s[None]
        e = k1*(x**2+y**2)+k2*((t-x)**2+(t-2-y)**2)+4*(x-y-2*al)**2
        return np.exp(-lam/2*e).sum(), e.min(), int((e == e.min()).sum())
    m = lambda *a: ' '.join('%d(%d)' % I(*a, t, 1)[1:] for t in range(-1, 4))
    print('(c) minima (number) at t = -1..3:  I_1', m(1, 2, 9), '  I_0', m(0, 2, 9))
    print('                                  J_1', m(1, 9, 2), '  J_0', m(0, 9, 2))
    for lam in (1., 2., 4., 8.):
        Z = lambda a, b: sum(I(a, 2, 9, t, lam)[0]*I(b, 9, 2, t, lam)[0] for t in range(-8, 11))
        print("    lambda=%g: D = %.5f" % (lam, np.log(Z(1, 1)*Z(0, 0)/(Z(1, 0)*Z(0, 1)))), " (log 2/3 = %.5f)" % np.log(2/3))

# ---------- (d)
def part_d():
    x, wx = np.polynomial.legendre.leggauss(160)
    for n in (1, 2, 3):
        for b in (.5, 1., 4.):
            L = 45/b; r = L*((x+1)/2)**2; wr = L*(x+1)/2*wx
            c, wc = (x, wx) if n == 3 else (np.cos(np.pi*(x+1)/2), np.pi/2*wx)   # angle between x and y
            r1, r2 = r[:, None], r[None]
            meas = np.outer(wr*r**(n-1), wr*r**(n-1))
            if n == 1:
                Zab = 4*(meas*np.exp(-b*np.sqrt(1+r1**2+r2**2))).sum(); om = 2.
            else:
                Zab = 0.
                for ci, wi in zip(c, wc): Zab += wi*(meas*np.exp(-b*np.sqrt(1+r1**2+r2**2+(r1*r2)**2*(1-ci**2)))).sum()
                om = 2*np.pi if n == 2 else 4*np.pi
                Zab *= om*(2. if n == 2 else 2*np.pi)
            Za = om*(wr*r**(n-1)*np.exp(-b*np.sqrt(1+r**2))).sum()
            ex = "  exact %.6f" % np.log(b*(b+2)/(b+1)**2) if n == 2 else ""
            print("(d) n=%d b=%g: D = %.6f%s" % (n, b, np.log(Zab*np.exp(-b)/Za**2), ex))

# ---------- (e)
def part_e():
    r = np.linspace(0, 80, 800001); w = np.exp(-r); d = r[1]-r[0]
    I = lambda k: ({1: 2, 2: 2*np.pi, 3: 4*np.pi}[k]*r**(k-1)*w).sum()*d-(2*.5*d if k == 1 else 0)
    M = np.full((3, 3), .5)+.5*np.eye(3)
    print("(e) Z ratio %.6f (8/pi^2 = %.6f); determinant ratio %.6f (27/32 = %.6f)" % (I(1)**3*I(3)/I(2)**3, 8/np.pi**2, np.linalg.det(M[:2, :2])**3/np.linalg.det(M), 27/32))

# ---------- (f)
def part_f(seed=11):
    rng = np.random.default_rng(seed); worst = np.inf; gap = 0.
    for _ in range(20):
        X, Y, Z = 3, 3, 2
        idx = {p: i for i, p in enumerate(itertools.product(range(X), range(Y), range(-Z, Z)))}
        refl = lambda p: (p[0], p[1], -1-p[2])
        cs = {}
        def coup(a, b):
            k = min((tuple(sorted((a, b))), tuple(sorted((refl(a), refl(b))))))
            return cs.setdefault(k, float(np.exp(rng.normal(0, 1.5))))
        A = np.zeros((len(idx),)*2); src = {}
        for p, i in idx.items():
            for d in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)):
                r = tuple(np.add(p, d)); c = coup(p, r); A[i, i] += c
                if r in idx: A[i, idx[r]] -= c
                if p[2] == -1 and d == (0, 0, 1): src[p[:2]] = (i, idx[r], c)
        def E(cells):
            b = np.zeros(len(idx)); k = 0.
            for x in cells: lo, hi, c = src[x]; b[hi] += c; b[lo] -= c; k += c
            return k-b@np.linalg.solve(A, b)                # min of sum c (ds - 1_A)^2
        pl = list(src)
        for _ in range(30):
            Aset = {x for x in pl if rng.random() < .5}; B = {x for x in pl if rng.random() < .5}
            if Aset <= B or B <= Aset: continue
            worst = min(worst, E(Aset)+E(B)-E(Aset | B)-E(Aset & B))
        a, b, c = [{x} for x in rng.permutation(pl)[:3].tolist() and [pl[k] for k in rng.choice(len(pl), 3, replace=False)]]
        gap = max(gap, abs(E(a | b)+E(b | c)+E(a | c)-E(a)-E(b)-E(c)-E(a | b | c)))
    print("(f) Prop. 6: min of E(A)+E(B)-E(AuB)-E(AnB) = %.3e (> 0); MMI third difference %.1e" % (worst, gap))

# ---------- (g)
def part_g(seed=5):
    rng = np.random.default_rng(seed); worst = np.inf; free = np.inf; trials = 1500
    for t in range(trials):
        m = 5 if t % 2 else 4; n = int(rng.integers(1, 13)); lab = [0, 1, 2]+[int(x) for x in rng.integers(0, 3, m-3)]
        E = [(i, j) for i in range(m) for j in range(i)]+[(i, None) for i in range(m)]
        gauss = [any(k is not None and lab[k] == 2 for k in e) for e in E]
        mixed = [i for i, g in enumerate(gauss) if not g]
        base = np.exp(rng.normal(0, 1.5, len(E))); jump = np.exp(rng.normal(0, 2.5, len(E))); p = rng.random(len(E))
        P = []
        for i, j in E:
            v = np.zeros(m); v[i] = 1
            if j is not None: v[j] = -1
            P.append(np.outer(v, v))
        P = np.array(P); Z = {k: 0. for k in range(1, 8)}
        for ch in itertools.product((0, 1), repeat=len(mixed)):
            kap = base.copy(); pr = 1.
            for i, c in zip(mixed, ch): kap[i] += c*jump[i]; pr *= p[i] if c else 1-p[i]
            M = np.tensordot(kap, P, 1)
            for k in Z:
                ii = [x for x in range(m) if k >> lab[x] & 1]
                Z[k] += pr*np.linalg.det(M[np.ix_(ii, ii)])**(-n/2)
        mar = np.log(Z[7]*Z[1]*Z[2]*Z[4]/(Z[3]*Z[5]*Z[6]))
        worst = min(worst, mar)
    print("(g) Prop. 8: %d random graphs, min of log[Z_ABC Z_A Z_B Z_C/(Z_AB Z_BC Z_CA)] = %.2e" % (trials, worst))

if __name__ == '__main__':
    for p in (sys.argv[1] if len(sys.argv) > 1 else 'abcdefg'): globals()['part_'+p]()
