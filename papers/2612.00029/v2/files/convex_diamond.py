"""Convex example with thick deformations (Section 7): K = {|x|+|y|<=1}, A = K cut at y >= -1+e, B = K with y <= 0.
a = upper triangle (height 1, width 2), b = lower tip (height e, width 2e).  D from (4) by Gauss-Legendre on each pair
of straight segments (they are at distance >= 1-e, so the integrand is smooth), and the gauge part again from (4') as
an area integral of 4/r^4 over the two triangles.  Units: lambda/16pi^2, as in Section 2."""
import numpy as np, sys

def seg(p, q): return (np.array(p, float), np.array(q, float))

def line_part(e, n=100):
    x, w = np.polynomial.legendre.leggauss(n); u = (x + 1) / 2; wu = w / 2
    a0 = [seg((1, 0), (-1, 0))]; a1 = [seg((1, 0), (0, 1)), seg((0, 1), (-1, 0))]
    b0 = [seg((-e, -1 + e), (e, -1 + e))]; b1 = [seg((-e, -1 + e), (0, -1)), seg((0, -1), (e, -1 + e))]
    def I(S, T):
        out = np.zeros(2)
        for p, q in S:
            X = p + np.outer(u, q - p); dX = q - p
            for r, s in T:
                Y = r + np.outer(u, s - r); dY = s - r
                W = (np.outer(wu, wu) / ((X[:, None] - Y[None]) ** 2).sum(-1)).sum()
                out += [np.linalg.norm(dX) * np.linalg.norm(dY) * W, -(dX @ dY) * W]
        return out
    # (4): D = lambda/8pi^2 * int [F11 - F10 - F01 + F00]; factor 2 converts to units lambda/16pi^2
    return 2 * (I(a1, b1) - I(a1, b0) - I(a0, b1) + I(a0, b0))

def gauge_area(e, n=40):
    x, w = np.polynomial.legendre.leggauss(n); u = (x + 1) / 2; wu = w / 2
    U, V = np.meshgrid(u, u, indexing="ij"); W = np.outer(wu, wu)
    def tri(P0, P1, P2):
        P0, P1, P2 = map(np.array, (P0, P1, P2))
        pts = P0 + U[..., None] * (P1 - P0) + (U * V)[..., None] * (P2 - P1)
        d = P1 - P0; f = P2 - P1
        return pts.reshape(-1, 2), (W * U * abs(d[0] * f[1] - d[1] * f[0])).ravel()
    A, wa = tri((0, 1), (1, 0), (-1, 0)); B, wb = tri((0, -1), (e, -1 + e), (-e, -1 + e))
    r2 = ((A[:, None] - B[None]) ** 2).sum(-1)          # 1600 x 1600, about 20 MB
    # (4'): lambda/2pi^2 int int r^-4 = lambda/16pi^2 * 8 int int r^-4
    return 8 * (wa[:, None] * wb[None] / r2 ** 2).sum()

if __name__ == "__main__":
    lead = lambda e: np.pi * (2 ** .5 - 1) * (2 ** .5 - 2) * e
    for e in [0.01, 0.05, 0.1, 0.2, 0.3]:
        sc, ga = line_part(e)
        print(f"e={e:<5} scalar {sc:+.6e}  gauge {ga:+.6e} (area {gauge_area(e):+.6e})  D {sc+ga:+.6e}  leading {lead(e):+.6e}")
    print("V_a(0,-1) =", np.pi * 2 ** .5 / 4 - np.pi / 2)
