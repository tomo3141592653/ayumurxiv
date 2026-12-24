"""Test of the flow behind the optimality theorem. Usage: check_optimal_flow.py k lam N ...   (k=0: RN background)
V1=V0-g exp(-((x-1)/.35)^2) with a zero of F at k.  S(kappa)=(lam/N)(kappa-1/2)prod_{n<=N}(kappa-n-1/2)/(kappa+n+1/2) (5/(kappa+5))^7.
dV/deta = (1/2 pi i) int_{iR} S_eta(-z) 4z R_z' dz + 2 S_eta(-k)(phi_k^2)'/n,  S_eta=S/(1+eta S),  R_z=phi_z f_z/F(z).
At eta=1 the Jost function must be F1(1+S), so F2=F1 at n+1/2, n<=N. Prints that test, and N^(1-2k) max|v|, max|v|e^x, N^(1-2k) log u(1)."""
import sys, numpy as np
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq
k=float(sys.argv[1]); lam=float(sys.argv[2]); Ns=[int(a) for a in sys.argv[3:]]
X=12.; m=2000; y=np.linspace(.03,1,m+1); x=X*y**2; h=np.diff(x); xm=x[:-1]+h/2
bump=lambda x:np.exp(-((x-1)/.35)**2); V0=lambda x:-.25/np.sinh(x)**2
def solve(z,W):      # W=V+1/4x^2 at nodes, midpoints ; returns phi,phi',f,f' at nodes and F
    z=np.atleast_1d(z).astype(complex); k2=z*z; Wn,Wm=W; n=len(z); a=x[0]
    U=np.empty((m+1,n),complex); P=U.copy(); u=1+(k2+Wn[0])*a*a/4; p=(k2+Wn[0])*a/2; U[0],P[0]=u,p
    for i in range(m):
        H=h[i]; A,M,B=k2+Wn[i],k2+Wm[i],k2+Wn[i+1]; r0,r1,r2=1/x[i],1/xm[i],1/x[i+1]
        a1,b1=p,A*u-p*r0; q,s=u+H/2*a1,p+H/2*b1; a2,b2=s,M*q-s*r1; q,s=u+H/2*a2,p+H/2*b2; a3,b3=s,M*q-s*r1; q,s=u+H*a3,p+H*b3; a4,b4=s,B*q-s*r2
        u=u+H/6*(a1+2*a2+2*a3+a4); p=p+H/6*(b1+2*b2+2*b3+b4); U[i+1],P[i+1]=u,p
    sq=np.sqrt(x)[:,None]; ph,dp=sq*U,sq*P+U/(2*sq)
    G=np.empty((m+1,n),complex); K=G.copy(); g=np.ones(n,complex); q=0*g; G[m],K[m]=g,q   # f=e^{-zx}g
    Vn,Vm=Wn-.25/x**2,Wm-.25/xm**2; v=Vn[m]; g=1+v/(4+4*z); q=-2*v/(4+4*z); G[m],K[m]=g,q  # tail ~e^{-2x}
    for i in range(m,0,-1):
        H=-h[i-1]; A,M,B=Vn[i],Vm[i-1],Vn[i-1]
        a1,b1=q,2*z*q+A*g; s,t=g+H/2*a1,q+H/2*b1; a2,b2=t,2*z*t+M*s; s,t=g+H/2*a2,q+H/2*b2; a3,b3=t,2*z*t+M*s; s,t=g+H*a3,q+H*b3; a4,b4=t,2*z*t+B*s
        g=g+H/6*(a1+2*a2+2*a3+a4); q=q+H/6*(b1+2*b2+2*b3+b4); G[i-1],K[i-1]=g,q
    j=int(np.argmin(abs(x-2))); e=np.exp(-z*x[:,None]); f,fp=e*G,e*(K-z*G); return ph,dp,f,fp,(f*dp-fp*ph)[j]
def pack(v,g):
    c=CubicSpline(x,v); w=lambda x:V0(x)+.25/x**2-g*bump(x); return w(x)+v,w(xm)+c(xm)
z0=np.zeros(m+1); g=0.
if k>0: g=0.; Fk=lambda g:solve(k,pack(z0,g))[4][0].real
if k>0:
    while Fk(g+.5)>0: g+=.5
    g=brentq(Fk,g,g+.5,xtol=1e-12)
gx,gw=np.polynomial.legendre.leggauss(10); ed=np.arange(0,44.1,.6)
tau=np.concatenate([(a+b)/2+(b-a)/2*gx for a,b in zip(ed,ed[1:])]); wt=np.concatenate([(b-a)/2*gw for a,b in zip(ed,ed[1:])])
print('k',k,'g',g,'lam',lam)
for N in Ns:
    def S(q):
        q=np.asarray(q,complex); o=lam/N*(q-.5)*(5/(q+5))**7
        for n in range(1,N+1): o=o*(q-n-.5)/(q+n+.5)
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
    q=np.r_[np.arange(N+1)+.5,1.,2.,3.3]; A,B=solve(q,pack(z0,g)),solve(q,pack(v,g)); r=(B[4]/A[4]).real-1
    if k>0: print('  F2(k)/F1\'(k)',(solve(k,pack(v,g))[4]).real)
    p=1-2*k; u=(B[0][:,0]/A[0][:,0]).real; i=int(np.argmin(abs(x-1)))
    print('N',N,'S(-k)',S(-k).real,' max|F2/F1-1| at n+1/2:',abs(r[:N+1]).max(),' at 1,2,3.3:',r[N+1:],'S:',S([1,2,3.3]).real)
    print('   N^p max|v| %.4f  max|v|e^x %.4f  N^p log u(1) %.5f  N max|log u| %.4f'%(N**p*abs(v).max(),(abs(v)*np.exp(x))[x<9].max(),N**p*np.log(u[i]),N*abs(np.log(u)).max()),flush=True)
