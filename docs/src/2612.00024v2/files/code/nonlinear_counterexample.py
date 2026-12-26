"""近似なしの反例: RN と違うのに、全部の l でラブ数が 0 の計量を作り、独立に方程式を解いて確かめる"""
import numpy as np
from scipy.integrate import solve_ivp, simpson
from scipy.interpolate import CubicSpline
from scipy.linalg import solve
import sys
al,c,amp=.4,1000.,float(sys.argv[1]) if len(sys.argv)>1 else .3
u=np.linspace(0,16,16001); t=np.sinh(u/2)**2; ct=c*t
base=np.exp(-ct**al*np.cos(np.pi*al))*np.sin(ct**al*np.sin(np.pi*al))*np.sinh(u/2)
W0=[ct**m*base for m in (2,3,4)]; W0=[w/np.abs(w).max() for w in W0]
tau=np.linspace(0,60,3001); th=np.tanh(np.pi*tau)
C=np.cos(np.outer(tau,u)); wu=np.full(len(u),u[1]); wu[0]=wu[-1]=u[1]/2
H=[2*C@(w*wu) for w in W0]
# -Im g = (pi/2) eps h tanh; G'(0)=G'''(0)=0 にして地平線でなめらかにする
M=np.array([[simpson(h*th*tau**p,x=tau) for h in H] for p in (1,3)])
v=np.linalg.svd(M)[2][-1]; om=sum(a*w for a,w in zip(v,W0)); hh=sum(a*b for a,b in zip(v,H)); eps=amp/np.abs(np.pi/2*hh*th).max()
om=om*eps; h=sum(a*b for a,b in zip(v,H))*eps
s_=np.linspace(0,40,4001); mI=np.pi/2*h*th
G=2/np.pi*np.array([simpson(mI*np.sin(tau*x),x=tau) for x in s_])
Re=np.array([simpson(G*np.cos(a*s_),x=s_) for a in tau]); r=1/((1+Re)**2+mI**2)-1
print('max|r|=%.3f  r(60)=%.1e  G(40)=%.1e'%(abs(r).max(),r[-1],G[-1]))
X=5.0; NC=int(sys.argv[2]) if len(sys.argv)>2 else 300; NG=int(sys.argv[3]) if len(sys.argv)>3 else 240
from numpy.polynomial import chebyshev as Ch, legendre as Le
E0=1e-3
def ode(k2,V=None):
    k2=np.atleast_1d(k2).astype(float); n=len(k2); q=k2+1/12
    y0=np.r_[1+q*E0**2/4,q*E0/2]                       # w=phi/sqrt(x): w''+w'/x=(k^2+V+1/4x^2)w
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
    y=xi*(g_+1)/2; w=xi*gw/2; Fy=ph(y); fx=ph(np.array([xi])); A=(Fy.T*B)@Fy; b=(Fy.T*B)@fx; b=b[:,0]
    k_=solve(np.eye(NG)+A*w[None,:],-b); K[i]=-(fx[:,0]**2*B).sum()-(k_*w)@b
co=Ch.chebfit(2*xc/X-1,K,NC-1); dc=Ch.chebder(co)*2/X
dV=lambda z:2*Ch.chebval(2*np.asarray(z)/X-1,dc)
print('最後の Chebyshev 係数 %.1e'%abs(co[-5:]).max()); print('V2-V1 at x=.05,.5,1,1.5,2,2.5,3,4:',np.array2string(dV(np.array([.05,.5,1,1.5,2,2.5,3,4])),precision=4))
z=np.linspace(.01,3.6,3000)
for k in (.5,1.5,2.5,3.5,1.,2.,3.):
    a,da=phi(k*k,z); b,db=phi(k*k,z,dV); W=(a*db-da*b)[0]; J=simpson(np.abs(dV(z))*a[0]*b[0],x=z)
    hk=2*np.sum(om*np.cosh(k*u)*wu)
    j=[np.searchsorted(z,q) for q in (3.2,3.4,3.59)]; print('kappa=%.1f  Wr/J at x=3.2,3.4,3.6: %9.1e %9.1e %9.1e  h/J=%9.2e'%(k,*(W[j]/J),hk/J))
