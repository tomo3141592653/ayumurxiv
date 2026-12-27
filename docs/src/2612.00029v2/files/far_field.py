"""Far-field formula for a bump p and a dent q on a straight line at distance T (Proposition 2 and Section 5).

  I(p,q) = log W(p,q) - log W(p) - log W(q) + log W(0)
         ~ C_D a_p a_q / T^4  +  (C_D^2 c^2 / 4) h_D[p] h_D[q] / T^(2 Delta),
  a_p = int p,   h_D[p] = -(1/2) int int (p(s)-p(s'))^2 |s-s'|^(Delta-4) ds ds'   (negative for 1 < Delta < 3),
  C_D = 12 B(lambda),   c^2 = C_FFO^2/(C_F^2 C_O) = [(2-Delta)(3-Delta)]^2/36 * C_1^2.
The strong-subadditivity quantity for a dent and a bump is D = -I.

 (1) weak coupling: Delta = 1 + gamma, gamma = lambda/4 pi^2, C_D = 3 lambda/4 pi^2, c^2 = lambda/72 pi^2.
     The second term must reproduce the scalar part (lambda/8 pi^2) dl_p dl_q / T^2 of the exact order-lambda integral.
 (2) the distance T* beyond which D < 0, for cos^4 profiles of half-width 1:
     intermediate coupling with Delta_1 and C_1^2 from the literature, and strong coupling.
"""
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.integrate import simpson
from scipy.special import gamma, iv

from weak_coupling import area, bump, extra_length


def h_functional(hh, w, Delta, n=400, kmax=400.0, nk=40001):
    """h_D[p] in Fourier space: c(al) int |p^(k)|^2 |k|^(al-1) dk/2pi, al = 4 - Delta, c(al) = 2 Gamma(1-al) sin(pi al/2)."""
    al = 4 - Delta
    xg, wg = leggauss(n)
    u = xg * w
    p, _ = bump(u, hh, w)
    k = np.linspace(0, kmax / w, nk)
    phat = (wg * w * p) @ np.cos(np.outer(u, k))
    c = 2 * gamma(1 - al) * np.sin(np.pi * al / 2)
    return c * 2 * simpson(phat**2 * k ** (al - 1), x=k) / (2 * np.pi)


def B(lam):
    s = np.sqrt(lam)
    return s * iv(2, s) / (4 * np.pi**2 * iv(1, s))


if __name__ == "__main__":
    w = 1.0
    print("(1) weak coupling: -gamma h/2 -> (1/2) int p'^2 as gamma -> 0")
    for hh in (0.2, 0.5):
        dl2 = 0.5 * hh**2 * np.sum(leggauss(400)[1] * bump(leggauss(400)[0], 1.0, w)[1] ** 2)
        for g in (0.2, 0.05, 0.01):
            print(f"   height {hh}, gamma={g}: -gamma h/2 = {-g*h_functional(hh, w, 1+g)/2:.5f};  (1/2) int p'^2 = {dl2:.5f};  exact extra length = {extra_length(hh, w):.5f}")
    print("   so (C_D^2 c^2/4) h_p h_q -> (C_D/gamma)^2 c^2 dl_p dl_q = 9 (lambda/72 pi^2) dl_p dl_q = (lambda/8 pi^2) dl_p dl_q")
    print("(2) T* for a dent and a bump of height 0.5, half-width 1")
    a = area(0.5, w)
    print("   intermediate coupling; Delta_1 from Grabner-Gromov-Julius (arXiv:2001.11039, App. E), C_1^2 from Cavaglia et al. (arXiv:2107.08510, Table II)")
    for g, De, C2 in ((0.5, 1.443398, 0.2053), (1.5, 1.766430, 0.32728)):
        lam = (4 * np.pi * g) ** 2
        cF = ((2 - De) * (3 - De)) ** 2 / 36 * C2
        h = h_functional(0.5, w, De)
        Rr = 4 * a * a / (12 * B(lam) * cF * h * h)
        print(f"   g={g}, lambda={lam:.1f}, Delta_1={De}: c^2={cF:.6f}, T* = {Rr**(1/(4-2*De)):.3g}")
    print("   strong coupling, c^2 = 5/(18 lambda), Delta_1 = 2 - 5/sqrt(lambda) [+ 295/(24 lambda) - 305/(16 lambda^1.5)]")
    for lam in (100, 400, 1000, 10000):
        s = np.sqrt(lam)
        for De in (2 - 5 / s, 2 - 5 / s + 295 / (24 * lam) - 305 / (16 * lam**1.5)):
            h = h_functional(0.5, w, De)
            Rr = 4 * a * a / (12 * B(lam) * (5 / (18 * lam)) * h * h)
            print(f"   lambda={lam}: Delta_1={De:.4f}, T* = {Rr**(1/(4-2*De)):.3e}")
