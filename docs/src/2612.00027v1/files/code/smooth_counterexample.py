"""地平線でも滑らかな反例: 全モーメントが0で原点で平らな G を直接選び、方程式を独立に解いて確かめる
G(s)=eps*Im Q(sqrt(cosh s-1)), Q(u)=exp(-b(1-iu/u0)^a - c(-iu)^(-1/2))  使い方: smooth_counterexample.py [amp] [節点]"""
import numpy as np, sys
from scipy.integrate import solve_ivp, simpson
from scipy.linalg import solve
from numpy.polynomial import chebyshev as Ch, legendre as Le
amp=float(sys.argv[1]) if len(sys.argv)>1 else .3; NC=int(sys.argv[2]) if len(sys.argv)>2 else 200; NG=NC
a_,b,u0,c=.6,4.,1.,6.
s=np.linspace(0,24,24001); u=np.sqrt(2)*np.sinh(s/2); u[0]=1e-9
G=np.exp(-b*(1-1j*u/u0)**a_-c*(-1j*u)**-.5).imag; G[0]=0
ds=s[1]
tau=np.linspace(0,60,3001); th=np.tanh(np.pi*tau)
def tr(f): return np.array([f(x)@G for x in tau])*ds
mI=tr(lambda x:np.sin(x*s)); Re=tr(lambda x:np.cos(x*s)); e=amp/np.hypot(Re,mI).max(); G*=e; mI*=e; Re*=e
r=1/((1+Re)**2+mI**2)-1
Th=lambda k:2*np.sum(G*np.sinh(k*s))*ds
print('max|r|=%.3f r(60)=%.1e'%(abs(r).max(),r[-1]))
print('Theta(n)/絶対値の積分, n=1..5:',['%.1e'%(Th(n)/(2*np.sum(abs(G)*np.sinh(n*s))*ds)) for n in range(1,6)])
def h(k): d=1e-4; return (Th(k)/np.tan(np.pi*k) if abs(k-round(k))>1e-6 else (Th(k+d)-Th(k-d))/(2*d)/np.pi)/np.pi
X=6.0; E0=1e-3
def ode(k2,V=None):
    k2=np.atleast_1d(k2).astype(float); n=len(k2); q=k2+1/12
    y0=np.r_[1+q*E0**2/4,q*E0/2]
    def f(z,y):
        U=k2+(1/12-z*z/60 if z<.02 else 1/(4*z*z)-1/(4*np.sinh(z)**2))+(V(z) if V else 0)
        return np.r_[y[n:],U*y[:n]-y[n:]/z]
    return solve_ivp(f,(E0,X),y0,rtol=1e-12,atol=1e-14,method='DOP853',dense_output=True).sol,n
def phi(k2,z,V=None):
    S,n=ode(k2,V); y=S(z); w,d=y[:n],y[n:]; return np.sqrt(z)*w,np.sqrt(z)*d+w/(2*np.sqrt(z))
it=slice(0,3001,5); T=tau[it]; wt=np.full(len(T),T[1]); wt[0]=wt[-1]=T[1]/2
S,n=ode(-T**2); g_,gw=Le.leggauss(NG); B=T*th[it]*r[it]*wt
def ph(z): z=np.maximum(z,E0); return np.sqrt(z)*S(z)[:n]
xc=X/2*(1-np.cos(np.pi*(np.arange(NC)+.5)/NC)); K=np.zeros(NC)
for i,xi in enumerate(xc):
    y=xi*(g_+1)/2; w=xi*gw/2; Fy=ph(y); fx=ph(np.array([xi])); A=(Fy.T*B)@Fy; q=((Fy.T*B)@fx)[:,0]
    K[i]=-(fx[:,0]**2*B).sum()-(solve(np.eye(NG)+A*w[None,:],-q)*w)@q
co=Ch.chebfit(2*xc/X-1,K,NC-1); dc=Ch.chebder(co)*2/X
dV=lambda z:2*Ch.chebval(2*np.asarray(z)/X-1,dc)
print('最後の Chebyshev 係数 %.1e'%abs(co[-5:]).max()); print('V2-V1 at x=.05,.5,1,1.5,2,2.5,3:',np.array2string(dV(np.array([.05,.5,1,1.5,2,2.5,3])),precision=4))
z=np.linspace(.01,5.2,5000)
for k in (.5,1.5,2.5,1.,.75,2.):
    a,da=phi(k*k,z); p,dp=phi(k*k,z,dV); W=(a*dp-da*p)[0]; J=simpson(np.abs(dV(z))*a[0]*p[0],x=z)
    j=[np.searchsorted(z,q) for q in (3.6,4.2,4.8,5.19)]; print('kappa=%.2f Wr/J at x=3.6,4.2,4.8,5.2: %9.2e %9.2e %9.2e %9.2e  予言 %9.2e'%(k,*(W[j]/J),h(k)/J))
