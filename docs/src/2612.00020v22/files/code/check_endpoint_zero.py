"""Ingredients of the endpoint estimate for k=0 (RN background).  z=i tau, F0=sqrt(2/pi)Gamma(z+1)/Gamma(z+1/2).
(1) F0(kappa) = -(2 sqrt2/pi) int_0^inf (d/dy e^{-2 kappa y}) (1-e^{-2y})^(-1/2) dy / 2
(2) phi0(x,kappa) = sqrt(sinh x)/(sqrt2 pi) int_{-x}^{x} e^{kappa u} (cosh x-cosh u)^(-1/2) du
(3) Green function G(x,x')= sqrt(sinh x sinh x') Gamma-free: density (1/2) P_{-1/2}(Z), Z=(cosh x cosh x'-cosh u)/(sinh x sinh x'), |u|<x-x'
(4) total variation of Psi(y)=(1/2 pi i) int M e^{-2zy} dz, M=4 z^2 Lam/((z^2-1/4) F0^2 F0^-), Lam=2 phi phi'-2 phi^2 (log phi(x,1/2))', for x from 0.01 to 8
(5) L1 error of the Jackson mean of Psi (t variable), times m."""
import numpy as np, mpmath as mp
from scipy.special import loggamma
k=mp.mpf('1.3'); F0=lambda q:mp.sqrt(2/mp.pi)*mp.gamma(q+1)/mp.gamma(q+.5)
print('(1)',mp.nstr(mp.sqrt(2)*2/mp.pi*k*mp.quad(lambda v:2*v*mp.e**(-2*k*v*v)/mp.sqrt(-mp.expm1(-2*v*v)),[0,1,6])/F0(k)-1,3))
Pf=lambda n,c:mp.hyp2f1(-n,n+1,1,(1-c)/2)
ph=lambda x,q:mp.sqrt(mp.sinh(x))*Pf(q-.5,mp.cosh(x))
x=mp.mpf('1.7'); xp=mp.mpf('.4')
print('(2)',mp.nstr(mp.sqrt(mp.sinh(x))*mp.sqrt(2)/mp.pi*mp.quad(lambda v:2*v*mp.cosh(k*(x-v*v))/mp.sqrt(2*mp.sinh(x-v*v/2)*mp.sinh(v*v/2)),[0,mp.sqrt(x)])/ph(x,k)-1,3))
# G solves G''=(kappa^2+V0)G, G(x',x')=0, G'=1
from scipy.integrate import solve_ivp
g=solve_ivp(lambda s,Y:[Y[1],(1.69-.25/np.sinh(s)**2)*Y[0]],(.4,1.7),[0,1],rtol=1e-11,atol=1e-13).y[0,-1]
Z=lambda u:(mp.cosh(x)*mp.cosh(xp)-mp.cosh(u))/(mp.sinh(x)*mp.sinh(xp))
print('(3)',mp.nstr(mp.quad(lambda u:mp.cosh(k*u)*Pf(-.5,Z(u)),[0,x-xp])/g-1,3))
# (4) phi0(x,i tau) by the ODE in x for many tau at once
dt=.02; tau=(np.arange(0,60000)+.5)*dt; z=1j*tau
L=.5*np.log(2/np.pi)+loggamma(z+1)-loggamma(z+.5); F=np.exp(L); Fm=np.conj(F)
from scipy.special import j0,j1
def phis(xs):      # Magnus-free: closed form by Mehler with Gauss-Chebyshev after u=x sin(a)
    n=4000; a=(np.arange(n)+.5)*np.pi/2/n; out=[]
    for x in xs:
        u=x*np.sin(a); w=x*np.cos(a)/np.sqrt(2*np.sinh((x+u)/2)*np.sinh(x*np.sin((np.pi/2-a)/2)**2))*np.sqrt(np.sinh(x))*np.sqrt(2)/np.pi*(np.pi/2/n)
        out.append(np.array([np.cos(np.outer(tau[i:i+3000],u))@w for i in range(0,len(tau),3000)]).ravel())
    return out
def psi(x):
    e=1e-4*x; p0,pm,pp=phis([x,x-e,x+e]); dp=(pp-pm)/(2*e)
    h=[float(ph(x+s*e,.5)) for s in (-1,1)]; ml=np.log(h[1]/h[0])/(2*e)
    Lam=2*p0*dp-2*p0*p0*ml; M=4*z*z*Lam/((z*z-.25)*F*F*Fm)
    y=np.concatenate([np.linspace(1e-4,1,1500)**2*2,2+np.arange(1,1200)*.01])      # Psi = (1/pi) Re int_0^inf M e^{-2 i tau y} dtau
    cut=np.exp(-(tau/600)**4)
    return y,np.concatenate([(np.exp(-2j*np.outer(b,tau))@(M*cut)).real for b in np.array_split(y,30)])*dt/np.pi
import sys
xs=[float(v) for v in sys.argv[1:]] or [.05,.3,1,3,6]
for x in xs:
    y,P=psi(x); t=np.arcsin(np.exp(-y)); T=lambda s:np.interp(s,t[::-1],P[::-1])
    s=(np.arange(40000)+.5)*2*np.pi/40000; r=np.minimum(s%np.pi,np.pi-s%np.pi); G=np.where(s<np.pi,1,-1)*T(np.maximum(r,t.min()))*np.minimum(1,r/t.min())
    fr=np.fft.rfft(G); res=[]
    for m in (8,16,32,64):
        u=np.arange(40000)*2*np.pi/40000; q=m//4; J=np.where(np.abs(np.sin(u/2))<1e-12,q,np.sin(q*u/2)/np.where(np.abs(np.sin(u/2))<1e-12,1,np.sin(u/2)))**4; J/=J.sum()
        R=G-np.fft.irfft(fr*np.fft.rfft(J),40000); res.append(m*np.abs(R[:10000]).mean()*np.pi/2)
    print('(4) x=%.2f Var=%.3f sup=%.3f'%(x,np.abs(np.diff(P)).sum(),np.abs(P).max()),'(5) m*L1 error:',np.round(res,3))
