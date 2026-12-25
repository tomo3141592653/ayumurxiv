"""Tests of the formulas in the proof of the nonlinear stability theorem, for D=t(t+d)-g t^3/(1+t)^2 (about 2 min).
For each pair: zeros of F_j; e^-theta - e^theta; axis integral + 2 residues; axis integral alone; the contour that avoids small zeros."""
import numpy as np,sys
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from scipy.special import loggamma
xs=np.array([.1,.3,1.,2.,4.,6.]); X=36.; x0=1e-3
class P:
    def __init__(s,d,g):
        s.d,s.g=d,g
        s.D=lambda t:t*(t+d)-g*t**3/(1+t)**2
        s.D1=lambda t:2*t+d-g*(3*t**2+t**3)/(1+t)**3
        s.D2=lambda t:2-6*g*t/(1+t)**4
        a=1e-4; t0=d*a*a/4*(1+a*a/12)
        s.y=solve_ivp(lambda x,y:np.sqrt(s.D(np.exp(y)))*np.exp(-y),(a,X),[np.log(t0)],rtol=1e-12,atol=1e-12,dense_output=True,method='DOP853').sol; s.grid()
    def t(s,x): return np.exp(s.y(x)[0])
    def V(s,x):
        t=s.t(x); return s.D2(t)/4-s.D1(t)**2/(16*s.D(t))-.25
    def grid(s):
        s.g1=np.unique(np.round(np.r_[np.geomspace(x0,.1,500),np.linspace(.1,6,2951)],12)); s.g2=np.r_[np.linspace(36,8,2801),np.linspace(8,1,3501)[1:]]
        W=lambda x:s.V(x)
        s.w=[]
        for g in (s.g1,s.g2):
            m=(g[1:]+g[:-1])/2; s.w.append((W(g),W(m),m))
        s.ix=[int(np.argmin(abs(s.g1-x))) for x in xs]
    def phi(s,z):
        z=np.atleast_1d(z).astype(complex);k2=z*z; g=s.g1; Vg,Vm,m=s.w[0]
        u=1+k2*x0**2/4; v=k2*x0/2; U=[];W=[]
        for i in range(len(g)):
            if i in s.ix: U.append(u);W.append(v)
            if i==len(g)-1: break
            h=g[i+1]-g[i]; A=k2+Vg[i]+.25/g[i]**2; M=k2+Vm[i]+.25/m[i]**2; B=k2+Vg[i+1]+.25/g[i+1]**2
            a1,b1=v,A*u-v/g[i]; p,q=u+h/2*a1,v+h/2*b1; a2,b2=q,M*p-q/m[i]; p,q=u+h/2*a2,v+h/2*b2; a3,b3=q,M*p-q/m[i]; p,q=u+h*a3,v+h*b3; a4,b4=q,B*p-q/g[i+1]
            u=u+h/6*(a1+2*a2+2*a3+a4); v=v+h/6*(b1+2*b2+2*b3+b4)
        S=np.array(U);v=np.array(W);r=np.sqrt(xs)[:,None]; return r*S,r*v+S/(2*r)
    def F(s,z):
        z=np.atleast_1d(z).astype(complex); g=s.g2; Vg,Vm,m=s.w[1]; v0=Vg[0]
        u=1+v0/(1+2*z); v=-v0/(1+2*z)
        for i in range(len(g)-1):
            h=g[i+1]-g[i]
            a1,b1=v,2*z*v+Vg[i]*u; p,q=u+h/2*a1,v+h/2*b1; a2,b2=q,2*z*q+Vm[i]*p; p,q=u+h/2*a2,v+h/2*b2; a3,b3=q,2*z*q+Vm[i]*p; p,q=u+h*a3,v+h*b3; a4,b4=q,2*z*q+Vg[i+1]*p
            u=u+h/6*(a1+2*a2+2*a3+a4); v=v+h/6*(b1+2*b2+2*b3+b4)
        e=np.exp(-z);f=e*u;fp=e*(v-z*u); p,dp=s.phi(z); return f*dp[2]-fp*p[2]
    def zeros(s):
        ks=np.linspace(-.3,.45,31); v=s.F(ks).real
        o=[]
        for i in range(30):
            if v[i]*v[i+1]<0:
                a,b=ks[i],ks[i+1]
                for _ in range(4):
                    q=np.linspace(a,b,41);w=s.F(q).real;j=int(np.nonzero(w[:-1]*w[1:]<=0)[0][0]);a,b=q[j],q[j+1]; wa,wb=w[j],w[j+1]
                o.append(a-wa*(b-a)/(wb-wa))
        return o
gx,gw=np.polynomial.legendre.leggauss(16)
def nodes(e): return np.concatenate([(a+b)/2+(b-a)/2*gx for a,b in zip(e,e[1:])]),np.concatenate([(b-a)/2*gw for a,b in zip(e,e[1:])])
def run(p1,p2,rho):
    ps=(p1,p2); Z=[p.zeros() for p in ps]; print('d,g',[(p.d,p.g) for p in ps],'zeros in (-.3,.45)',Z)
    ld=sum(np.array([p.D1(p.t(x))/(4*np.sqrt(p.D(p.t(x)))) for x in xs]) for p in ps)[:,None]
    def Lam(z):
        a,b=p1.phi(z);c,d=p2.phi(z); return a*d+b*c-a*c*ld
    def U(j,z): return 2*z*z*Lam(z)/((z*z-.25)*ps[j].F(z)*ps[j].F(-z))
    def res(j,k,e=.01):
        z=k+e*np.exp(2j*np.pi*np.arange(12)/12); return (U(j,z)*(z-k)).mean(1).real
    ph=[np.sqrt(2/p.d)*np.array([p.D(p.t(x)) for x in xs])**.25 for p in ps]; R=ph[0]/ph[1]
    print('  e^-th - e^th      ',(1/R-R).round(7))
    t,w=nodes(np.r_[0,.02,.1,.3,.6,np.arange(1,40.1,1.)]); 
    ax=lambda t,w:((U(1,1j*t)-U(0,1j*t))@w).real/np.pi
    r=0
    for j in (0,1):
        for k in Z[j]:
            if k>0:
                q=res(j,k,min(.01,abs(k)/2)); r=r+(2*j-1)*2*q
                # closed forms
                h=1e-4;Fp=((ps[j].F(k+h)-ps[j].F(k-h))/(2*h))[0]; Fm=ps[j].F(-k)[0]
                cf=(2*k*k*Lam(k)[:,0]/((k*k-.25)*Fp*Fm)).real; print('   residue circle/closed',abs(q-cf).max(), '1/n formula',(-4*k*k/(Fp*Fm)).real)
    print('  axis+2Res (ratio) ',(ax(t,w)+r).round(7)); print('  axis only         ',ax(t,w).round(7))
    t,w=nodes(np.r_[rho,.3,.6,np.arange(1,40.1,1.)]); th,wt=nodes(np.linspace(-np.pi/2,np.pi/2,3)); z=rho*np.exp(1j*th)
    c=ax(t,w)+(((U(1,z)-U(0,z))*z)@wt).real/(2*np.pi)
    for j in (0,1):
        for k in Z[j]:
            if abs(k)<rho: c=c+(2*j-1)*res(j,k,min(.01,abs(k)/2))
            elif k>0: c=c+(2*j-1)*2*res(j,k)
    print('  contour formula   ',c.round(7),' rho',rho)
def Fr(p,a=.4):
    z=-a+1j*np.array([0,.5,1,3,10,30.]);F0=np.sqrt(2/np.pi)*np.exp(loggamma(z+1)-loggamma(z+.5)); print('Fratio*(1+|k|) at Re=-a',(abs(p.F(z)/F0-1)*(1+abs(z))).round(3))
if __name__=='__main__':
    for g in (2.2,2.6,3.,3.4,3.8): print(g,P(.3,g).zeros())
    a=P(.3,3.4); Fr(a)
    run(P(.5,1.),P(.3,3.4),.1); run(P(.3,3.2),P(.4,3.5),.1); run(P(.3,1.7),P(.3,2.3),.1)
