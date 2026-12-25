"""The flow behind Theorem optexp (adapted from check_optimal_flow.py): S=(lam*Theta/N)(kappa^2-1/4)(5/(kappa+5))^8 prod, Theta=log N (case i) or 1 (case ii).
(paper's lambda = lam*5^8). Case ni or nii: noisy data, S times (1+kappa/N)^(-N) (Theorem optexp (iii)).
Usage: flow_theta.py k lam case(i|ii|ni|nii) N..."""
import sys, numpy as np
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq
k=float(sys.argv[1]); lam=float(sys.argv[2]); case=sys.argv[3]; noise=case[0]=='n'; case=case.lstrip('n'); Ns=[int(a) for a in sys.argv[4:]]
X=14.; m=2400; y=np.linspace(.03,1,m+1); x=X*y**2; h=np.diff(x); xm=x[:-1]+h/2
bump=lambda x:np.exp(-((x-1)/.35)**2); V0=lambda x:-.25/np.sinh(x)**2
def solve(z,W):
    z=np.atleast_1d(z).astype(complex); k2=z*z; Wn,Wm=W; n=len(z); a=x[0]
    U=np.empty((m+1,n),complex); P=U.copy(); u=1+(k2+Wn[0])*a*a/4; p=(k2+Wn[0])*a/2; U[0],P[0]=u,p
    for i in range(m):
        H=h[i]; A,M,B=k2+Wn[i],k2+Wm[i],k2+Wn[i+1]; r0,r1,r2=1/x[i],1/xm[i],1/x[i+1]
        a1,b1=p,A*u-p*r0; q,s=u+H/2*a1,p+H/2*b1; a2,b2=s,M*q-s*r1; q,s=u+H/2*a2,p+H/2*b2; a3,b3=s,M*q-s*r1; q,s=u+H*a3,p+H*b3; a4,b4=s,B*q-s*r2
        u=u+H/6*(a1+2*a2+2*a3+a4); p=p+H/6*(b1+2*b2+2*b3+b4); U[i+1],P[i+1]=u,p
    sq=np.sqrt(x)[:,None]; ph,dp=sq*U,sq*P+U/(2*sq)
    G=np.empty((m+1,n),complex); K=G.copy()
    Vn,Vm=Wn-.25/x**2,Wm-.25/xm**2; v=Vn[m]; g=1+v/(4+4*z); q=-2*v/(4+4*z); G[m],K[m]=g,q
    for i in range(m,0,-1):
        H=-h[i-1]; A,M,B=Vn[i],Vm[i-1],Vn[i-1]
        a1,b1=q,2*z*q+A*g; s,t=g+H/2*a1,q+H/2*b1; a2,b2=t,2*z*t+M*s; s,t=g+H/2*a2,q+H/2*b2; a3,b3=t,2*z*t+M*s; s,t=g+H*a3,q+H*b3; a4,b4=t,2*z*t+B*s
        g=g+H/6*(a1+2*a2+2*a3+a4); q=q+H/6*(b1+2*b2+2*b3+b4); G[i-1],K[i-1]=g,q
    j=int(np.argmin(abs(x-2))); e=np.exp(-z*x[:,None]); f,fp=e*G,e*(K-z*G); return ph,dp,f,fp,(f*dp-fp*ph)[j]
def pack(v,g):
    c=CubicSpline(x,v); w=lambda x:V0(x)+.25/x**2-g*bump(x); return w(x)+v,w(xm)+c(xm)
z0=np.zeros(m+1); g=0.
if k>0:
    Fk=lambda g:solve(k,pack(z0,g))[4][0].real
    while Fk(g+.5)>0: g+=.5
    g=brentq(Fk,g,g+.5,xtol=1e-12)
gx,gw=np.polynomial.legendre.leggauss(10); ed=np.arange(0,44.1,.6)
tau=np.concatenate([(a+b)/2+(b-a)/2*gx for a,b in zip(ed,ed[1:])]); wt=np.concatenate([(b-a)/2*gw for a,b in zip(ed,ed[1:])])
print('k',k,'g',g,'lam',lam,'case',case)
sig=min(.5,1-2*k); p=1-2*k
def prof(ph):   # s(x), D(x) from phi(x,1/2)
    r=.5*ph**2; s=np.r_[0,np.cumsum((r[1:]+r[:-1])/2*h)]+x[0]**2/4   # s-1 ; start: phi^2/2 ~ x/2
    c=CubicSpline(x,r); s=np.array([0]+[c.integrate(x[i],x[i+1]) for i in range(m)]).cumsum()+x[0]**2/4
    return s,r*r
for N in Ns:
    Th=np.log(N) if case=='i' else 1.
    def S(q):
        q=np.asarray(q,complex); o=lam*Th/N*(q*q-.25)*(5/(q+5))**8
        for n in range(1,N+1): o=o*(q-n-.5)/(q+n+.5)
        if noise: o=o*np.exp(-N*np.log1p(q/N))
        return o
    def X_(v,eta):
        W=pack(v,g); ph,dp,f,fp,F=solve(1j*tau,W); s=S(-1j*tau); s=s/(1+eta*s)
        o=((dp*f+ph*fp)/F*(s*4j*tau)).real@wt/np.pi
        if k>0:
            ph,dp,f,fp,_=solve(k,W); ph,dp=ph[:,0].real,dp[:,0].real; f=f[:,0].real; j=int(np.argmin(abs(x-3))); b=ph[j]/f[j]; ph=np.where(x>3,b*f,ph); dp=np.where(x>3,b*fp[:,0].real,dp)
            n=np.trapezoid(ph**2,x)+x[0]**2/2; s=S(-k).real; o=o+2*s/(1+eta*s)*2*ph*dp/n
        return o
    v=z0.copy(); st=4
    for i in range(st):
        d=1/st; t=i*d; a=X_(v,t); b=X_(v+d/2*a,t+d/2); c=X_(v+d/2*b,t+d/2); e=X_(v+d*c,t+d); v=v+d/6*(a+2*b+2*c+e)
    q=np.r_[np.arange(N+1)+.5,1.,2.,-k if k>0 else -.25,-.5]; A,B=solve(q,pack(z0,g)),solve(q,pack(v,g)); r=(B[4]/A[4])-1
    w=Th*np.exp(-x)*np.minimum(np.exp(x)/N,N/np.exp(x))**sig
    u=(B[0][:,0]/A[0][:,0]).real; i1=int(np.argmin(abs(x-1)))
    s1,D1=prof(A[0][:,0].real); s2,D2=prof(B[0][:,0].real)
    msk=x<np.log(N)+3.5
    c=CubicSpline(np.log(s2),np.log(D2)); rat=np.exp(c(np.log(s1[msk]))-np.log(D1[msk]))-1
    j=np.argmax(abs(rat))
    print('N',N,' max|F2/F1-1| at n+1/2 (n=0..N):%.2e'%abs(r[:N+1]).max(),' (F2/F1-1-S) at 1,2,-k|-1/4:',np.abs(r[N+1:N+4]-S(q[N+1:N+4])),'S(-k|-1/4)=%.3e'%S(q[N+3]).real,' F2/F1-1 at -1/2: %.2e'%abs(r[N+4]))
    print('   sup|v|/(lam w)=%.3f at x=%.2f | sup|u-1|/(lam w)=%.3f | theta(1) N^p/(lam Th)=%.4f | sup|D2/D1-1| N^p/(lam Th)=%.4f at s=%.2f | sup|s1-s2|/(lam Th)=%.3f'%(
        (abs(v)/w)[msk].max()/lam,x[msk][np.argmax((abs(v)/w)[msk])],(abs(u-1)/w)[msk].max()/lam,N**p*np.log(u[i1])/lam/Th,N**p*abs(rat).max()/lam/Th,1+s1[msk][j],abs(s1-s2)[msk].max()/lam/Th),flush=True)
    if noise:
        qq=np.arange(N+1,2*N+9)+.5; print('   noisy data: max|S(l+1/2)|, l>N: %.2e ; 2^-N = %.2e'%(abs(S(qq)).max(),2.**-N))
