"""Order-lambda test of strong subadditivity for the Maldacena-Wilson loop (Proposition 1).

  log W(C) = (lambda/16 pi^2) w(C),
  w(C) = oint oint ds dt (|x'(s)||x'(t)| - x'(s).x'(t)) / |x(s)-x(t)|^2      (theta^I constant).
The first term in the numerator is the scalar exchange, the second the gauge field.

For A = C u a and B = C u b with a, b disjoint and attached to different arcs of the boundary of C,
  D = log[W(A u B) W(A n B) / (W(A) W(B))] = (lambda/16 pi^2) * 2 int_{arc a} int_{arc b} [F(1,1) - F(1,0) - F(0,1) + F(0,0)],
where F(i,j) is the integrand with the arc of a deformed (i=1) or not, and the same for b. No diagonal singularity appears.

Part 1: a straight line, region below it, bumps p(s) = h cos^4(pi s/2w) on |s| < w.
   two bumps:        D = +I(p, q)
   a dent and a bump: C carries the dent, a fills it in, b is the bump:  D = -I(p, q) with p < 0 < q
Part 2: the unit disk with a dent at phi = pi and a bump at phi = 0, r = 1 -+ h cos^4(pi (phi - phi0)/2 width).
All numbers are D in units of lambda/(16 pi^2).
"""
import numpy as np
from numpy.polynomial.legendre import leggauss


def bump(u, h, w):
    c = np.cos(np.pi * u / (2 * w))
    s = np.sin(np.pi * u / (2 * w))
    return h * c**4, -h * 4 * c**3 * s * np.pi / (2 * w)


def line_cross(h1, w1, h2, w2, T, n=400):
    """I(p,q) for a line; returns [scalar part, gauge part]."""
    xg, wg = leggauss(n)
    u, v = xg * w1, xg * w2
    p, dp = bump(u, h1, w1)
    q, dq = bump(v, h2, w2)
    U, V = np.meshgrid(u, v, indexing="ij")
    W = np.outer(wg * w1, wg * w2)

    def F(P, dP, Q, dQ):
        r2 = (U - (V + T)) ** 2 + (P - Q) ** 2
        return np.sqrt(1 + dP**2) * np.sqrt(1 + dQ**2) / r2, -(1 + dP * dQ) / r2

    P, dP = p[:, None] + 0 * V, dp[:, None] + 0 * V
    Q, dQ = q[None, :] + 0 * U, dq[None, :] + 0 * U
    Z = 0 * U
    return [2 * np.sum(W * (F(P, dP, Q, dQ)[k] - F(P, dP, Z, Z)[k] - F(Z, Z, Q, dQ)[k] + F(Z, Z, Z, Z)[k])) for k in range(2)]


def extra_length(h, w, n=400):
    xg, wg = leggauss(n)
    return np.sum(wg * w * (np.sqrt(1 + bump(xg * w, h, w)[1] ** 2) - 1))


def area(h, w, n=400):
    xg, wg = leggauss(n)
    return np.sum(wg * w * bump(xg * w, h, w)[0])


def disk_curve(phi, amp, phi0, width):
    u = (phi - phi0 + np.pi) % (2 * np.pi) - np.pi
    inside = np.abs(u) < width
    cc = np.where(inside, np.cos(np.pi * u / (2 * width)), 0.0)
    ss = np.where(inside, np.sin(np.pi * u / (2 * width)), 0.0)
    r = 1 + amp * cc**4
    dr = -amp * 4 * cc**3 * ss * np.pi / (2 * width)
    x = np.stack([r * np.cos(phi), r * np.sin(phi)])
    dx = np.stack([dr * np.cos(phi) - r * np.sin(phi), dr * np.sin(phi) + r * np.cos(phi)])
    return x, dx


def disk_cross(eps_a, eps_b, pa, pb, width, n=300):
    """I for deformations of the unit circle near phi = pa and phi = pb; returns (scalar, gauge)."""
    xg, wg = leggauss(n)
    u, v = pa + xg * width, pb + xg * width
    W = np.outer(wg, wg) * width * width

    def F(ea, eb):
        x, dx = disk_curve(u, ea, pa, width)
        y, dy = disk_curve(v, eb, pb, width)
        r2 = (x[0][:, None] - y[0][None, :]) ** 2 + (x[1][:, None] - y[1][None, :]) ** 2
        sc = np.hypot(dx[0], dx[1])[:, None] * np.hypot(dy[0], dy[1])[None, :]
        ga = -(dx[0][:, None] * dy[0][None, :] + dx[1][:, None] * dy[1][None, :])
        return sc / r2, ga / r2

    return [2 * np.sum(W * (F(eps_a, eps_b)[k] - F(eps_a, 0)[k] - F(0, eps_b)[k] + F(0, 0)[k])) for k in range(2)]


def w_full(amp_a, amp_b, pa, pb, width, n=4000):
    """w(C) of the whole closed curve by brute force (midpoint rule, diagonal handled by the smooth limit)."""
    phi = (np.arange(n) + 0.5) * 2 * np.pi / n
    x1, d1 = disk_curve(phi, amp_a, pa, width)
    x2, d2 = disk_curve(phi, amp_b, pb, width)
    x = x1 + x2 - np.stack([np.cos(phi), np.sin(phi)])
    dx = d1 + d2 - np.stack([-np.sin(phi), np.cos(phi)])
    sp = np.hypot(dx[0], dx[1])
    num = sp[:, None] * sp[None, :] - (dx[0][:, None] * dx[0][None, :] + dx[1][:, None] * dx[1][None, :])
    r2 = (x[0][:, None] - x[0][None, :]) ** 2 + (x[1][:, None] - x[1][None, :]) ** 2
    np.fill_diagonal(r2, 1.0)
    M = num / r2
    # diagonal limit of the integrand: kappa^2 |x'|^2 / 2
    ddx = np.gradient(dx, 2 * np.pi / n, axis=1, edge_order=2)
    kap = (dx[0] * ddx[1] - dx[1] * ddx[0]) / sp**3
    np.fill_diagonal(M, 0.5 * kap**2 * sp**2)
    return M.sum() * (2 * np.pi / n) ** 2


if __name__ == "__main__":
    w = 1.0
    print("Part 1: line. columns: T | two bumps: scalar, gauge, D=+I | dent and bump: scalar, gauge, D=-I | far field 2 dl^2/T^2, 12 a^2/T^4")
    for h in (0.5, 1.0):
        dl, ar = extra_length(h, w), area(h, w)
        print(f" height {h}, half-width {w}: extra length dl = {dl:.5f}, area a = {ar:.5f}")
        for T in (2.5, 3, 4, 6, 8, 12, 20, 40, 100):
            s1, g1 = line_cross(h, w, h, w, T)
            s2, g2 = line_cross(-h, w, h, w, T)
            print(f"  {T:6.1f} | {s1:+.3e} {g1:+.3e} {s1+g1:+.3e} | {s2:+.3e} {g2:+.3e} {-(s2+g2):+.3e} | {2*dl*dl/T**2:.3e} {12*ar*ar/T**4:.3e}")
    print("Part 2: unit disk, dent at phi=pi (depth h), bump at phi=0 (height h). columns: half-width, h | I scalar, I gauge, D=-I | D for two bumps")
    for width, h in ((0.1, 0.03), (0.2, 0.05), (0.2, 0.1), (0.3, 0.15), (0.5, 0.25), (0.8, 0.3), (1.2, 0.4)):
        s, g = disk_cross(-h, h, np.pi, 0.0, width)
        s2, g2 = disk_cross(h, h, np.pi, 0.0, width)
        print(f"  {width:.2f} {h:.2f} | {s:+.4e} {g:+.4e} {-(s+g):+.4e} | {s2+g2:+.4e}")
    print("Part 3: the case (0.5, 0.25) from four closed curves, w(bump) + w(dent) - w(disk) - w(dent+bump), n = 2000, 4000")
    for n in (2000, 4000):
        vals = [w_full(-0.25 * (i in (1, 3)), 0.25 * (i in (0, 3)), np.pi, 0.0, 0.5, n) for i in range(4)]
        # i=0: bump only, i=1: dent only, i=2: disk, i=3: dent+bump
        print(f"  n={n}: D = {vals[0] + vals[1] - vals[2] - vals[3]:+.6e}   (w(disk) = {vals[2]:.6f}, 2 pi^2 = {2*np.pi**2:.6f})")
