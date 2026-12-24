"""Sum-rule decomposition for the free complex scalar and the free Dirac fermion.

Input: the smooth-limit coefficients sigma^(p), a(theta) = sum_p sigma^(p) (pi-theta)^(2p+2),
quoted in Tables of Helmes et al., arXiv:1606.03096 (App. A), and kappa = 0.0794, 0.0722
(three digits, same paper, Sec. on duality).  Tail of the series: sigma^(p) -> 2 kappa / pi^(2p+3).
"""
from mpmath import mp, mpf, pi, tan, sin, cos, log, lambertw, sqrt, asin
mp.dps = 30
ths = 2*asin(sqrt(lambertw(2)/2)); M = 16*tan(ths/4)*(cos(ths/2)-log(sin(ths/2)))
B = [mpf(1)/128, (20+3*pi**2)/(9216*pi**2), mpf('5.34655497e-5'), mpf('5.40160621e-6'),
     mpf('5.45758486e-7'), mpf('5.51156763e-8'), mpf('5.57181927e-9'), mpf('5.63580458e-10')]
F = [mpf(1)/128, (16+3*pi**2)/(9216*pi**2), mpf('4.8129970e-5'), mpf('4.8552317e-6'),
     mpf('4.9173353e-7'), mpf('4.9777097e-8'), mpf('5.0411447e-9')]
def run(name, C, kap, dk):
    sig = C[0]
    print(f"== {name}: sigma={sig}, kappa={kap}±{dk}")
    print("  sigma^(p) pi^(2p+3)/2 :", [mp.nstr(c*pi**(2*p+3)/2, 8) for p, c in enumerate(C)])
    def a_da(th, kappa, tail=True):
        x = pi-th
        a = sum(c*x**(2*p+2) for p, c in enumerate(C))
        da = -sum(c*(2*p+2)*x**(2*p+1) for p, c in enumerate(C))
        if tail:  # sum_{p>=P} 2k/pi^(2p+3) x^(2p+2)
            P = len(C); q = (x/pi)**2
            a += 2*kappa/pi*q**(P+1)/(1-q)
            # d/dx of q^(P+1)/(1-q), q = x^2/pi^2
            dq = 2*x/pi**2
            da += -2*kappa/pi*dq*((P+1)*q**P/(1-q) + q**(P+1)/(1-q)**2)
        return a, da
    for th0, lab in [(ths, 'theta*'), (pi/2, 'pi/2')]:
        res = []
        for kk, tail in [(kap, True), (kap, False), (kap+dk, True), (kap-dk, True)]:
            a, da = a_da(th0, kk, tail)
            res.append((4/sig)*tan(th0/4)*(a/2 - sin(th0/2)*da))
        m0 = 16*tan(th0/4)*(cos(th0/2)-log(sin(th0/2)))
        a, da = a_da(th0, kap)
        print(f"  {lab}: a={mp.nstr(a,10)} a'={mp.nstr(da,10)}  m={mp.nstr(m0,9)}")
        print(f"     m+D_SSA = {mp.nstr(res[0],10)} (no tail {mp.nstr(res[1],10)}; kappa±: {mp.nstr(res[2],10)}, {mp.nstr(res[3],10)})")
        dssa = res[0]-m0; tot = kap/sig
        print(f"     D_SSA={mp.nstr(dssa,7)}  kappa/sigma={mp.nstr(tot,6)}±{mp.nstr(dk/sig,2)}  D_conv={mp.nstr(tot-res[0],5)}  total D={mp.nstr(tot-M,5)}  share={mp.nstr(dssa/(tot-m0),4)}")
    a, da = a_da(pi/2, kap); print("  check a(pi/2) =", mp.nstr(a, 8))
print("theta*=", ths, "M=", M)
run("complex scalar", B, mpf('0.0794'), mpf('0.00005'))
run("Dirac fermion", F, mpf('0.0722'), mpf('0.00005'))

# --- sign checks of the two hypotheses with the pole-subtracted representation
#     a = 2 pi k/(theta(2pi-theta)) - 2k/pi + sum_p (sigma^(p) - 2k/pi^(2p+3)) x^(2p+2)
from mpmath import diff, linspace
def rep(C, kap):
    d = [c - 2*kap/pi**(2*p+3) for p, c in enumerate(C)]
    return lambda th: 2*pi*kap/(th*(2*pi-th)) - 2*kap/pi + sum(c*(pi-th)**(2*p+2) for p, c in enumerate(d))
for name, C, kap in [("complex scalar", B, mpf('0.0794')), ("Dirac fermion", F, mpf('0.0722'))]:
    a = rep(C, kap); sig = C[0]
    S = lambda th: diff(a, th, 2) + diff(a, th)/sin(th)
    Fu = lambda u: sqrt(u)*a(4*mp.atan(sqrt(u)))
    us = tan(ths/4)**2
    minS = min(S(t)/sig for t in linspace(ths, pi-mpf('0.01'), 300))
    minF = min(diff(Fu, u, 2)/sig for u in linspace(us/400, us, 400))
    print(f"{name}: min S/sigma on [theta*,pi) = {mp.nstr(minS,5)}; min F''/sigma on (0,u*] = {mp.nstr(minF,5)}")
    # direct quadrature of the two integrals (same representation), compare with end-point formula
    from mpmath import quad
    K = lambda psi: tan(psi/2)*(cos(ths/2)+log(sin(psi/2)/sin(ths/2)))
    dssa = (4/sig)*tan(ths/4)*quad(lambda p: K(p)*S(p), linspace(ths, pi-mpf('1e-3'), 9))
    dconv = (4/sig)*quad(lambda t: t*diff(Fu, t, 2), linspace(mpf('1e-12'), us, 9))
    print(f"   quadrature: D_SSA={mp.nstr(dssa,7)}  D_conv={mp.nstr(dconv,6)}  sum+M={mp.nstr(dssa+dconv+M,7)}  (kappa/sigma={mp.nstr(kap/sig,7)})")
