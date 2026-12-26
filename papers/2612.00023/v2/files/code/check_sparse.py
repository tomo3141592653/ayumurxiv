"""Sparse sets of multipoles (converse of the uniqueness theorem), at the RN profile, V_0=-1/(4 sinh^2 x).
G_a = v_a f_a/F(a) = sinh x P_{a-1/2}(cosh x) Q_{a-1/2}(cosh x).
(a) int_0^oo G_a' G_k dx = 1/(4a(a+k)); this is dF(k)/F(k) = -H(k) for one a.
(b) the Cauchy formula H(k) = int w(u)/(k+a) du and int a w du = 0, for L = {2,4,8,...}."""
import mpmath as mp, numpy as np
mp.mp.dps=20
def PQ(nu,x):
    z=mp.cosh(x)
    P=mp.hyp2f1(-nu,nu+1,1,-mp.sinh(x/2)**2)
    q=mp.exp(-2*x)      # Q_nu(cosh x)=sqrt(pi) G(nu+1)/G(nu+3/2) e^{-(nu+1)x} 2F1(1/2,nu+1;nu+3/2;e^{-2x})
    Q=mp.sqrt(mp.pi)*mp.gamma(nu+1)/mp.gamma(nu+1.5)*mp.exp(-(nu+1)*x)*mp.hyp2f1(.5,nu+1,nu+1.5,q)
    return P,Q
def G(a,x):
    P,Q=PQ(a-.5,x); return mp.sinh(x)*P*Q
def dG(a,x):
    h=mp.mpf(10)**-5*x; return (G(a,x-2*h)-8*G(a,x-h)+8*G(a,x+h)-G(a,x+2*h))/(12*h)
print('(a) quadrature, 1/(4a(a+k))')
for a in (mp.mpc(2),mp.mpc(2,1),mp.mpc(2,4)):
    for k in (.5,1.5,3.5):
        f=lambda y:dG(a,mp.exp(y))*G(k,mp.exp(y))*mp.exp(y)      # x=e^y
        v=mp.quad(f,[-22,-12,-6,-3,-1.5,-.5,.5,1.5,2.5,3.2],maxdegree=5)
        e=1/(4*a*(a+k)); print(mp.nstr(a,3),k,mp.nstr(v,10),mp.nstr(e,10),'rel',mp.nstr(abs(v/e-1),2))
E=np.r_[.5,2.**np.arange(1,45)+.5]
def H(z):
    z=np.atleast_1d(np.asarray(z,complex)); r=np.exp(-np.sqrt(z+4))
    for l in E: r=r*(l-z)/(l+z+6)
    return r
t,wt=np.polynomial.legendre.leggauss(4000); y=9*t; u=np.sinh(y); du=9*wt*np.cosh(y); a=2+1j*u; w=H(-a)/(2*np.pi)
print('(b) int a w du =',abs(np.sum(a*w*du)))
for k in (.5,1.5,2.5,3.5,4.5,5.5,8.5): print(k,np.sum(w/(k+a)*du).real,H(k)[0].real)
