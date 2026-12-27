"""The tilt sum rule of Girault, Paulos and van Vliet (arXiv:2509.26561, eqs. (6.19), (6.20)) on the superblocks of
Liendo, Meneghelli and Mitev (arXiv:1806.01862).

One long multiplet L^Delta_[0,0] contributes F_Delta = k_Delta/(1-Delta) to f(chi).  The SO(5)-singlet channel of the
four-point function of the scalars, G = F chi^2 + (2/chi - 1) f - (chi^2 - chi + 1) f', then receives
(2/z - 1) k - (z^2 - z + 1) k' (times 1/(1-Delta)).  Its double discontinuity around z = 0 in the convention of
[GPvV], after continuing z -> z/(z-1), is

  d2(z) = z^-2 { (2/z - 1) k - (z^2 - z + 1) k'  -  cos(pi (Delta+1)) [ ((z-2)/z) k + (z^2 - z + 1) k' ] }.

The functional of [GPvV] is  int_0^1 (1-z)^2/z * d2(z) dz.  It is compared with the kernel R = (1-z)(1+z^3)/z^2
of this paper, 2 sin^2(pi Delta/2) int_0^1 R z^-2 k_Delta dz.  The ratio is -1.
"""
import mpmath as mp

mp.mp.dps = 25
k = lambda D, z: z ** (D + 1) * mp.hyp2f1(D + 1, D + 2, 2 * D + 4, z)
dk = lambda D, z: (D + 1) * z**D * mp.hyp2f1(D + 2, D + 2, 2 * D + 4, z)
R = lambda z: (1 - z) * (1 + z**3) / z**2
P = [0, 0.1, 0.5, 0.9, 0.99, 0.999, 1]

if __name__ == "__main__":
    print("Delta   GPvV functional    R functional     ratio")
    for D in (2.3, 2.5, 3, 3.7, 5.2):
        D = mp.mpf(D)
        c = mp.cos(mp.pi * (D + 1))
        d2 = lambda z: ((2 / z - 1) * k(D, z) - (z * z - z + 1) * dk(D, z)
                        - c * ((z - 2) / z * k(D, z) + (z * z - z + 1) * dk(D, z))) / z**2
        a = mp.quad(lambda z: (1 - z) ** 2 / z * d2(z), P)
        b = 2 * mp.sin(mp.pi * D / 2) ** 2 * mp.quad(lambda z: R(z) * k(D, z) / z**2, P)
        print(f"{float(D):<6}  {mp.nstr(a, 12):>15}  {mp.nstr(b, 12):>15}  {mp.nstr(a / b, 12)}")
