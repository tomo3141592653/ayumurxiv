"""Zeros of F near 0 (proof of Theorem 30, k = 0): V2 = V0 - lam e^{-x} with F2(0) = 0 or a small negative zero z2, V1 = V2 + mu e^{-1.5x} cos 2x.
Compares e^{-theta}-e^{theta} with the axis integrals plus residue, and with the formula in which both zeros are moved to 0; prints
the difference over |z1|+|z2| and the total variation of Psi_x.  Written by the reviewing Claude session."""
import numpy as np,sys
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
def V(x,lam,mu): return -.25/np.sinh(x)**2+.25/x**2 - lam*np.exp(-x)+mu*np.exp(-1.5*x)*np.cos(2*x)
def F0real(lam,mu,kap=0.):
    # F(kappa), small real kappa, by matching with f from infinity (Volterra by ODE for f e^{kx})
    f=lambda x,y:[y[1],(kap*kap+V(x,lam,mu)-.25/x**2)*y[0]]
    x0=1e-4
    p=solve_ivp(f,[x0,2],[x0**.5,.5*x0**-.5],rtol=1e-11,atol=1e-13).y[:,-1]
    L=40.
    g=lambda x,y:[y[1],2*kap*y[1]+(V(x,lam,mu)-.25/x**2)*y[0]]
    u=solve_ivp(g,[L,2],[1.,0.],rtol=1e-11,atol=1e-13).y[:,-1]
    fx=np.exp(-kap*2)*u[0]; fp=np.exp(-kap*2)*(u[1]-kap*u[0])
    return fx*p[1]-fp*p[0]
lam0=brentq(lambda l:F0real(l,0),0.01,3)
print('lam0',lam0,'F(0)=',F0real(lam0,0),'F at .05',F0real(lam0,0,.05),flush=True)
def zero(l,mu):
    try:return brentq(lambda k:F0real(l,mu,k),-.2,.2)
    except Exception:return np.nan
T=60.
tau=np.unique(np.concatenate([np.geomspace(1e-6,.3,700),np.linspace(.3,T,3000)]))
wt=np.gradient(tau)
k2=np.append(-tau**2,.25)
xs=np.unique(np.concatenate([np.geomspace(1e-4,.02,120),np.arange(.02,22,.004)]))
want=[.1,.5,1,2,4,7,10]
def run(lam,mu):
    v=lambda x:V(x,lam,mu)
    rhs=lambda x,c,e:(e,(k2+v(x))*c-e/x)
    c=np.ones_like(k2);e=xs[0]/2*(k2+v(xs[0]));sv={}
    for i in range(len(xs)-1):
        x=xs[i];h=xs[i+1]-x
        a1=rhs(x,c,e);a2=rhs(x+h/2,c+h/2*a1[0],e+h/2*a1[1]);a3=rhs(x+h/2,c+h/2*a2[0],e+h/2*a2[1]);a4=rhs(x+h,c+h*a3[0],e+h*a3[1])
        c=c+h/6*(a1[0]+2*a2[0]+2*a3[0]+a4[0]);e=e+h/6*(a1[1]+2*a2[1]+2*a3[1]+a4[1])
        for w in want:
            if abs(xs[i+1]-w)<=.0021 and w not in sv:
                X=xs[i+1];sv[w]=(X,X**.5*c,X**.5*(e+c/(2*X)))
    X=xs[-1];p=X**.5*c;pp=X**.5*(e+c/(2*X))
    return sv,np.exp(-1j*tau*X)*(pp[:-1]+1j*tau*p[:-1])
z=1j*tau
A=np.array
for (l2,m2,l1,m1) in [(lam0,0,lam0,.02),(lam0,0,lam0,-.02),(lam0-.01,0,lam0-.01,.004),(lam0,0,lam0,-.002)]:
    z2=0. if (l2==lam0 and m2==0) else zero(l2,m2); z1=zero(l1,m1)
    s1,F1=run(l1,m1);s2,F2=run(l2,m2)
    K1=(1+z)/(z-z1)*F1;K2=(1+z)/(z-z2)*F2
    F10=z/(1+z)*K1;F20=z/(1+z)*K2;c_=np.conj
    print('z2',z2,'z1',z1)
    for w in want:
        X,p1,d1=s1[w];_,p2,d2=s2[w]
        a=d1[-1]/p1[-1]+d2[-1]/p2[-1]; Lam=((d1*p2+p1*d2)-p1*p2*a)[:-1]
        th=np.log(p1[-1]/p2[-1]); lhs=np.exp(-th)-np.exp(th)
        pre=2*z**2*Lam/(z**2-.25)
        U1=(pre/abs(F1)**2).real;U2=(pre/abs(F2)**2).real
        ex=np.sum((U2-U1)*wt)/np.pi
        res=0
        if z1>1e-9:
            # Lambda at z1 ~ interpolate at small tau (even function): Lam(0)
            KK=abs(K1[0])**2
            res=-2*(2*z1**2*Lam[0].real/(z1**2-.25))*(-(1-z1**2)/(2*z1*KK))
        G0=F10-F20;M0=2*z**2*Lam/(z**2-.25)*(1/(F10*F20*c_(F20))+1/(F10*c_(F10)*F20))
        sz=np.sum((G0*M0).real*wt)/np.pi
        # Psi via M0 (PV): (1/pi) int Re(M0 e^{-2zy}) dtau ; Re handles PV
        y=np.concatenate([np.linspace(0,w+3,1200),np.geomspace(w+3.1,60,120)])
        Psi=A([np.sum((M0*np.exp(-2*z*q)).real*wt)/np.pi for q in y])
        print(' x=%4.1f lhs %.6f ratioform %.6f Szero %.6f diff/(|z|) %.3f maxLam %.3f TV %.3f sup %.3f Psi(end) %.3f'%(w,lhs,ex+res,sz,(lhs-sz)/(abs(z1)+abs(z2)+1e-300),abs(Lam).max(),abs(np.diff(Psi)).sum(),abs(Psi).max(),Psi[-1]),flush=True)
