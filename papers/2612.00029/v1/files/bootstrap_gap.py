"""Numerical lower bound on C^2 from the crossing equation of the half-BPS line, assuming that all long multiplets
L^Delta_[0,0] have Delta >= Delta_gap (linear programming).  Independent check of Theorem 1 (iii), not used in proofs.

  f(chi) = chi + C^2 F_B2(chi) + sum_n a_n F_{Delta_n}(chi),   (1-chi)^2 f(chi) + chi^2 f(1-chi) = 0.
Functional alpha[G] = sum_{n=0}^{N} c_n d^{2n} G(chi)/d chi^{2n} at chi = 1/2, G[F] = (1-chi)^2 F(chi) + chi^2 F(1-chi).
Impose alpha[G_Delta] >= 0 for Delta >= Delta_gap and alpha[G_B2] = -1, maximise alpha[G_id]; then C^2 >= alpha[G_id] = L(Delta_gap).

Usage: python bootstrap_gap.py [N]     (2N is the highest derivative; default N=5; the paper quotes N=5, 8, 11)
The linear programme is solved in double precision after rescaling; the result is rechecked with mpmath off the grid.
"""
import sys
import numpy as np
import mpmath as mp
from scipy.optimize import linprog

mp.mp.dps = 50


def taylor_half(F, deg):
    if hasattr(F, "taylor"):
        return F.taylor(deg)
    return mp.taylor(F, mp.mpf(1) / 2, deg)


def G_even_derivs(F, N):
    """Even derivatives of G[F] at 1/2: coefficients of t^{2n} in G[F](1/2+t), n=0..N, times (2n)!."""
    deg = 2 * N
    f = taylor_half(F, deg)  # F(1/2+t)=Σ f_k t^k
    # coefficients of (1/2-t)^2 F(1/2+t)
    a = [mp.mpf(0)] * (deg + 1)
    for k in range(deg + 1):
        a[k] += f[k] / 4
        if k + 1 <= deg:
            a[k + 1] -= f[k]
        if k + 2 <= deg:
            a[k + 2] += f[k]
    # the second term is t -> -t: even orders double, odd orders cancel
    return [2 * a[2 * n] * mp.factorial(2 * n) for n in range(N + 1)]


def hyp_taylor_half(a, b, c, deg):
    """Coefficients of 2F1(a,b;c;1/2+t) in t, from the three-term recursion of the hypergeometric equation."""
    a, b, c = mp.mpf(a), mp.mpf(b), mp.mpf(c)
    h = mp.mpf(1) / 2
    f = [mp.hyp2f1(a, b, c, h), a * b / c * mp.hyp2f1(a + 1, b + 1, c + 1, h)]
    for k in range(deg - 1):
        # (1/4)(k+2)(k+1) f_{k+2} + (c-(a+b+1)/2)(k+1) f_{k+1} - (k(k-1)+(a+b+1)k+ab) f_k = 0
        f.append(4 * ((k * (k - 1) + (a + b + 1) * k + a * b) * f[k]
                      - (c - (a + b + 1) / 2) * (k + 1) * f[k + 1]) / ((k + 2) * (k + 1)))
    return f[:deg + 1]


def pow_taylor_half(p, deg):
    """Coefficients of (1/2+t)^p in t."""
    p = mp.mpf(p)
    out = [mp.mpf(1) / 2 ** p]
    for k in range(deg):
        out.append(out[-1] * (p - k) / (k + 1) * 2)
    return out


def mul(u, v, deg):
    w = [mp.mpf(0)] * (deg + 1)
    for i, ui in enumerate(u):
        for j, vj in enumerate(v):
            if i + j <= deg:
                w[i + j] += ui * vj
    return w


class F_long:
    def __init__(self, D):
        self.D = mp.mpf(D)

    def taylor(self, deg):
        D = self.D
        w = mul(pow_taylor_half(D + 1, deg), hyp_taylor_half(D + 1, D + 2, 2 * D + 4, deg), deg)
        return [x / (1 - D) for x in w]

    def __call__(self, x):
        D = self.D
        return x ** (D + 1) / (1 - D) * mp.hyp2f1(D + 1, D + 2, 2 * D + 4, x)


def F_B2(x):
    return x - x * mp.hyp2f1(1, 2, 4, x)


def F_id(x):
    return x


def c2_bps(lam):
    x = mp.sqrt(lam)
    return 3 * mp.besseli(1, x) * mp.besseli(3, x) / mp.besseli(2, x) ** 2 - 1


_cache = {}


def vec_long(D, N):
    key = (mp.nstr(mp.mpf(D), 30), N)
    if key not in _cache:
        _cache[key] = G_even_derivs(F_long(D), N)
    return _cache[key]


def grid(gap, N=8):
    # fine at small Delta, coarse above; higher derivatives need larger Delta
    g1 = gap + np.concatenate([[0.0], np.geomspace(1e-4, 2.0, 160)])
    g2 = np.arange(gap + 2.0, 40.0, 0.05)
    g3 = np.geomspace(40.0, 60.0 * N, 300)
    return np.concatenate([g1, g2, g3])


def lower_bound_refined(gap, N, rounds=8, tol=1e-10):
    """Add the points where the functional is negative off the grid and solve again (cutting planes). Returns (L, coefficients, smallest relative value off the grid)."""
    extra = []
    for _ in range(rounds):
        L, coef, msg = lower_bound(gap, N, extra=extra)
        if L is None:
            return None, None, msg
        bad = scan(coef, gap, N)
        worst = min([b[0] for b in bad], default=mp.mpf(0))
        new = [b[1] for b in bad if b[0] < -tol]
        if not new:
            return L, coef, worst
        extra += new
    return L, coef, worst


def scan(coef, gap, N, step=0.0071):
    """Points where the relative value of alpha[G_Delta] is negative. Fine grid up to Delta=40, then ratio 1.003 up to 60N."""
    out = []
    D = gap
    dmax = 60.0 * N
    while D < dmax:
        v = G_even_derivs(F_long(D), N)
        val = sum(ci * vi for ci, vi in zip(coef, v))
        rel = val / max(abs(ci * vi) for ci, vi in zip(coef, v))
        if rel < 0:
            out.append((rel, D))
        D = D + step if D < 40 else D * 1.003
    return out


def lower_bound(gap, N, verbose=False, extra=(), box=1e9):
    """Lower bound on C^2 assuming only longs above the gap, with the functional (minimum rechecked with mpmath)."""
    vid = G_even_derivs(F_id, N)
    vb = G_even_derivs(F_B2, N)
    Ds = np.concatenate([grid(gap, N), np.array(list(extra), dtype=float)])
    V = [vec_long(D, N) for D in Ds]
    # Ruiz equilibration of rows and columns, in multiple precision, before the double-precision LP
    scale = [mp.mpf(1)] * (N + 1)
    rs = [mp.mpf(1)] * len(V)
    for _ in range(6):
        rs = [1 / max(abs(x * s) for x, s in zip(v, scale)) for v in V]
        scale = [1 / max(abs(V[i][n] * rs[i]) for i in range(len(V))) for n in range(N + 1)]
    rows = [[float(x * s * r) for x, s in zip(v, scale)] for v, r in zip(V, rs)]
    A = -np.array(rows)
    c = -np.array([float(x * s) for x, s in zip(vid, scale)])
    Aeq = np.array([[float(x * s) for x, s in zip(vb, scale)]])
    cn, an = np.abs(c).max(), np.abs(Aeq).max()
    res = linprog(c / cn, A_ub=A, b_ub=np.zeros(len(rows)), A_eq=Aeq / an, b_eq=[-1.0],
                  bounds=[(-box, box)] * (N + 1), method="highs")
    if res.status != 0:
        return None, None, res.message
    coef = [mp.mpf(float(x)) * s for x, s in zip(res.x, scale)]
    # recompute the value with mpmath
    nb = sum(ci * vi for ci, vi in zip(coef, vb))
    coef = [ci / (-nb) for ci in coef]
    L = sum(ci * vi for ci, vi in zip(coef, vid))
    return L, coef, "ok"


def check_positive(coef, gap, N, dmax=60.0, step=0.013):
    """Minimum of alpha[G_Delta] off the grid (relative to the largest component for each Delta)."""
    worst = (mp.inf, None)
    D = gap
    while D < dmax:
        v = G_even_derivs(F_long(D), N)
        val = sum(ci * vi for ci, vi in zip(coef, v))
        rel = val / max(abs(ci * vi) for ci, vi in zip(coef, v))
        if rel < worst[0]:
            worst = (rel, D)
        D += step
    return worst


if __name__ == "__main__":
    Ns = [int(x) for x in sys.argv[1:]] or [5]
    print("# C²_BPS(λ): ", [(lam, mp.nstr(c2_bps(lam), 8)) for lam in (0.01, 1, 10, 100, 1e4, 1e6)])
    for N in Ns:
        print(f"# highest derivative 2N={2*N}")
        table = []
        for gap in ((1.2, 1.4, 1.6, 1.8, 1.9, 2.0) if N <= 8 else (1.6, 1.8, 2.0)):
            L, coef, worst = lower_bound_refined(gap, N)
            if L is None:
                print(f"gap={gap}: LP failed {worst}")
                continue
            print(f"gap={gap:.2f}  L={mp.nstr(L, 10)}  smallest relative value off the grid={mp.nstr(worst, 3)}", flush=True)
            table.append((gap, L))
        if table:
            L2 = float(table[-1][1])
            # range of g reached by L(2), from C^2_BPS ~ 2 - 3/sqrt(lambda)
            print(f"  L(2)={L2:.6f} -> C^2_BPS(lambda) < L(2) for sqrt(lambda) <~ {3/(2-L2):.4g} (g <~ {3/(2-L2)/(4*np.pi):.4g})")
            gs = [float(t[0]) for t in table]
            Ls = [float(t[1]) for t in table]
            for g in (0.05, 0.25, 0.5, 1, 2, 4, 10, 100):
                lam = (4 * np.pi * g) ** 2
                c2 = float(c2_bps(lam))
                ub = np.interp(c2, Ls, gs) if Ls[0] < c2 < Ls[-1] else float("nan")
                print(f"  λ={lam:.4g} g={g} C²={c2:.6f}  Δ_1 ≤ {ub:.4f}")
