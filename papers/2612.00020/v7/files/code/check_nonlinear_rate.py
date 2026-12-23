"""線形化しない安定性の定理（べき p<1）の式の検算（約15秒）。D=t(t+d)+g t^3/(1+t)^3, (d,g)=(0.5,1.5) と (0.8,3)。どちらも RN でなく、温度も違う。
Lam(x,k)=(phi1 phi2)'(x,k)-(phi1 phi2)(x,k)*(log phi1 phi2)'(x,1/2), theta=log phi1/phi2 (kappa=1/2)
(a) (2/pi) int tau^2/(tau^2+1/4) Lam [1/|F2|^2-1/|F1|^2] dtau = -2 sinh theta
(b) (2/pi) int tau^2/(tau^2+1/4) Lam /|F1|^2 dtau = -exp(-theta)   （条件収束なので exp(-(eta tau)^2) を掛けて eta->0 を外挿。x=0.02, 0.05 は tau の上限 80 では足りない）
(a)+(1-d2/d1)(b) が (d2/d1)e^{-theta}(1-sqrt(D1/D2))
(c) sup (1+tau^2)|w-w0|: w=tau^2/(tau^2+1/4) Lam F0/(F1 F2 conj F2), w0 は RN の Lam0/|F0|^2。x によらず有界か（w2 は 1/(F1 conj F1 F2)）
(d) B_j=(w_j-w0 の変換) の全変動。x によらず有界か"""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import loggamma
from check_nonlinear_stability import prof,traj,V
P1=prof(.5,1.5); P2=prof(.8,3.); T=[traj(P1),traj(P2)]
X=24.; xs=np.array([.02,.05,.15,.5,1.,2.,4.,7.]); X0=2e-3
g,w=np.polynomial.legendre.leggauss(16); ed=np.r_[0,.1,.3,.6,np.arange(1,80.1,.5)]
tau=np.concatenate([(a+b)/2+(b-a)/2*g for a,b in zip(ed,ed[1:])]); W=np.concatenate([(b-a)/2*w for a,b in zip(ed,ed[1:])])
def solve(vf):                      # u=phi/sqrt x。kappa^2=-tau^2 と 1/4
    k2=np.r_[-tau**2,.25]; n=len(k2)
    # xs までは RK4（刻みは tau に合わせる）、X まで続けて F を取る
    grid=np.unique(np.r_[np.geomspace(X0,.3,3000),np.arange(.3,X,.0012),X,xs]); y=[]; u=1+k2*X0**2/4; v=k2*X0/2
    q=lambda x:(vf(x)+.25/x**2)
    a=grid[:-1];h=np.diff(grid); qa=q(grid); qm=q(a+h/2); keep={}
    for i,(x,hh) in enumerate(zip(a,h)):
        if x in xs: keep[x]=(u.copy(),v.copy())
        A=k2+qa[i];M=k2+qm[i];B=k2+qa[i+1]; xm=x+hh/2; xb=x+hh
        k1u,k1v=v,A*u-v/x; u2,v2=u+hh/2*k1u,v+hh/2*k1v; l1u,l1v=v2,M*u2-v2/xm
        u3,v3=u+hh/2*l1u,v+hh/2*l1v; m1u,m1v=v3,M*u3-v3/xm; u4,v4=u+hh*m1u,v+hh*m1v; n1u,n1v=v4,B*u4-v4/xb
        u=u+hh/6*(k1u+2*l1u+2*m1u+n1u); v=v+hh/6*(k1v+2*l1v+2*m1v+n1v)
    sq=np.sqrt(X); ph=sq*u; dp=sq*v+u/(2*sq); F=np.exp(-1j*tau*X)*(dp[:-1]+1j*tau*ph[:-1])
    r=np.sqrt(xs)[:,None]; U=np.array([keep[x][0] for x in xs]); Vv=np.array([keep[x][1] for x in xs])
    return r*U, r*Vv+U/(2*r), F
def prod(A,B): 
    p=A[0]*B[0]; dpp=A[0]*B[1]+A[1]*B[0]; return (dpp-p*(dpp[:,-1:]/p[:,-1:]))[:,:-1]
S1,S2=[solve(lambda x,p=p,t=t:V(p,t(np.atleast_1d(x))[0])) for p,t in ((P1,T[0]),(P2,T[1]))]
S0=solve(lambda x:-.25/np.sinh(x)**2)
F0=np.sqrt(2/np.pi)*np.exp(loggamma(1+1j*tau)-loggamma(.5+1j*tau)); print('F0 の数値解の誤差',abs(S0[2]/F0-1).max())
F1,F2=S1[2],S2[2]; m=tau**2/(tau**2+.25); L=prod(S1,S2); d1,d2=P1[0],P2[0]
e=S1[0][:,-1]/S2[0][:,-1]; a=2/np.pi*(L*m*(1/abs(F2)**2-1/abs(F1)**2))@W
b0=[2/np.pi*(L*m/abs(F1)**2*np.exp(-(et*tau)**2))@W for et in (.04,.04/np.sqrt(2))]; b=(np.sqrt(2)*b0[1]-b0[0])/(np.sqrt(2)-1)
R=np.array([np.sqrt(P1[1](T[0](x)[0])/P2[1](T[1](x)[0])) for x in xs])
print('x    ',xs); print('(a)  ',a.round(5)); print(' 式  ',(1/e-e).round(5)); print('(b)  ',b.round(4)); print(' 式  ',(-1/e).round(4))
print('和   ',(a+(1-d2/d1)*b).round(4)); print(' 式  ',(d2/d1/e*(1-R)).round(4))
w0=m*prod(S0,S0)/abs(F0)**2; w=[m*L*F0/(F1*F2*F2.conj()),m*L*F0/(F1*F1.conj()*F2)]; sg=np.linspace(-40,40,8001); Es=np.exp(-1j*np.outer(sg,tau))
for j in (0,1):
    r=w[j]-w0; print('(c) w%d'%(j+1),((1+tau**2)*abs(r))[:,tau<30].max(axis=1).round(3))
    print('(d) B%d'%(j+1),np.array([np.trapezoid(abs(2/np.pi*(Es@(-1j*tau*q*np.exp(-(tau/40)**2)*W)).real),sg) for q in r]).round(3))
err=abs(a+(1-d2/d1)*b-d2/d1/e*(1-R)); print('比の式の差  x>=0.5:',err[xs>=.5].max(),' x=0.15:',err[2])
# x=0.15 の差は eta の外挿の誤差（eta=.08,.06,.045 で .046,.016,.005 と縮む）
assert abs(a-(1/e-e)).max()<1e-4 and err[xs>=.5].max()<5e-4 and err[2]<5e-3
