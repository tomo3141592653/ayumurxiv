"""束縛状態があるときの差の式の検算（kappa=1/2）。使い方: check_bound_state.py g2 [g1]。g1 を省くと D1=RN。
Delta(x,1/2) = phi1 phi2(1/2)(G2-G1)
 = (2/pi) int tau^2 phi1 phi2(x,i tau)[1/|F2|^2-1/|F1|^2]/(tau^2+1/4) dtau 
   + (F2 の零点 k の和) phi1 phi2(x,k)/(N(1/4-k^2)) - (F1 の同じ和),  N=int phi_j(x,k)^2 dx"""
import sys
import numpy as np
from scipy.integrate import solve_ivp, quad
from scipy.optimize import brentq
G=float(sys.argv[1]) if len(sys.argv)>1 else 3.4
def prof(d,g):
    return (d,lambda t:t*(t+d)-g*t**3/(1+t)**2,
            lambda t:2*t+d-g*(3*t**2+t**3)/(1+t)**3, lambda t:2-6*g*t/(1+t)**4)
PR=[prof(.3,float(sys.argv[2])) if len(sys.argv)>2 else prof(.5,0.),prof(.3,G)]; X=26.; xs=np.array([.3,1.,2.,4.])
def traj(p):
    d,D,_,_=p; x0=1e-4; t0=d*x0**2/4*(1+x0**2/12)
    return solve_ivp(lambda x,t:np.sqrt(D(t)),(x0,X),[t0],rtol=1e-11,atol=1e-18,dense_output=True,method='DOP853').sol
T=[traj(p) for p in PR]
def V(j,x):
    d,D,D1,D2=PR[j]; t=T[j](x)[0]; return D2(t)/4-D1(t)**2/(16*D(t))-.25
def sol(j,k2,ev=None,X=X):
    x0=1e-3
    f=lambda x,Y:[Y[1],-Y[1]/x+(k2+V(j,x)+.25/x**2)*Y[0],x*Y[0]**2]
    S=solve_ivp(f,(x0,X),[1.,0.,x0**2/2],rtol=1e-9,atol=1e-12,t_eval=np.append(xs,X),method='DOP853')
    u,du,N=S.y; x=S.t; ph=np.sqrt(x)*u; dp=np.sqrt(x)*du+u/(2*np.sqrt(x)); return ph,dp,N
def F2abs(j,tau):
    ph,dp,_=sol(j,-tau**2); return ph[:-1],dp[-1]**2+(tau*ph[-1])**2
gx,gw=np.polynomial.legendre.leggauss(20)
if __name__=='__main__':
    def zeros(j):
        w=lambda k:(lambda s:s[1][-1]+k*s[0][-1])(sol(j,k*k)); ks=np.linspace(.02,.499,25); v=[w(k) for k in ks]
        return [brentq(w,ks[i],ks[i+1],xtol=1e-13) for i in range(24) if v[i]*v[i+1]<0]
    Z=[zeros(0),zeros(1)]; print('零点 F1,F2',Z)
    tot=0
    for a,b in ((0,.3),(.3,1),(1,3),(3,8),(8,14)):
        for x,q in zip(gx,gw):
            s=(a+b)/2+(b-a)/2*x; (a1,f1),(a2,f2)=F2abs(0,s),F2abs(1,s); tot=tot+q*(b-a)/2*s*s*a1*a2*(1/f2-1/f1)/(s*s+.25)
    I=2/np.pi*tot; B=0
    for j in (0,1):
      for k in Z[j]:
        # 減衰解の数値の成長を避けるため、N は x=14 までで切り、尾を phi^2/(2k) で足す
        p,_,N=sol(j,k*k,X=14.); o,_,_=sol(1-j,k*k,X=14.); B=B+(2*j-1)*p[:-1]*o[:-1]/((N[-1]+p[-1]**2/(2*k))*(.25-k*k))
    L=[]
    for x in xs:
        g=[];ph=[]
        for p,S in zip(PR,T):
            t0=S(x)[0]; d,D=p[:2]; g.append(d/2*quad(lambda v:np.exp(v)/D(np.exp(v)),np.log(t0),40,limit=200)[0]); ph.append(np.sqrt(2/d)*D(t0)**.25)
        L.append(ph[0]*ph[1]*(g[1]-g[0]))
    print('積分  ',I);print('束縛  ',B);print('和    ',I+B);print('左辺  ',np.array(L))
