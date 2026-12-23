"""線形化しない安定性の要の式の検算。束縛状態の無い D1, D2 で
Delta(x,1/2) = phi1 phi2 (G2-G1),  G_j=(d_j/2) int_s^oo ds/D_j
             = (2/pi) int_0^oo tau^2 phi1 phi2(x,i tau) [1/|F2|^2-1/|F1|^2]/(tau^2+1/4) dtau
D1 = RN, D2 = RN + 正の変形（D''>=2 とは限らないが D2>=(s-1)^2）。温度は違える。"""
import numpy as np
from scipy.integrate import solve_ivp, quad
def prof(d,g):
    D=lambda t:t*(t+d)+g*t**3/(1+t)**3
    D1=lambda t:2*t+d+g*3*t**2/(1+t)**4
    return d,D,D1
P1=prof(.5,0.); P2=prof(.8,3.)
X=26.; xs=np.array([.3,1.,2.,4.])
def traj(p):                      # t(x)=s-1
    d,D,_=p; x0=1e-4; t0=d*x0**2/4*(1+x0**2/12)
    return solve_ivp(lambda x,t:np.sqrt(D(t)),(x0,X),[t0],rtol=1e-11,atol=1e-18,dense_output=True,method='DOP853').sol
def V(p,t):
    d,D,Dp=p; g=(D(1.)-1-d)*8
    D2=2+g*(6*t*(1+t)-12*t**2)/(1+t)**5
    return D2/4-Dp(t)**2/(16*D(t))-.25
T=[traj(P1),traj(P2)]
def phi(j,tau):
    p=(P1,P2)[j]; x0=1e-3; k2=-tau**2
    # phi=sqrt(x) u, u''+u'/x=(k2+V+1/(4x^2))u
    f=lambda x,Y:[Y[1],-Y[1]/x+(k2+V(p,T[j](x)[0])+.25/x**2)*Y[0]]
    S=solve_ivp(f,(x0,X),[1.,0.],rtol=1e-9,atol=1e-12,t_eval=np.append(xs,X),method='DOP853')
    u,du=S.y; ph=np.sqrt(np.append(xs,X))*u; dp=np.sqrt(X)*du[-1]+u[-1]/(2*np.sqrt(X))
    return ph[:-1],dp**2+(tau*ph[-1])**2
gx,gw=np.polynomial.legendre.leggauss(24)
def integ(a,b):
    r=0
    for x,w in zip(gx,gw):
        t=(a+b)/2+(b-a)/2*x; (a1,F1),(a2,F2)=phi(0,t),phi(1,t); r=r+w*(b-a)/2*t*t*a1*a2*(1/F2-1/F1)/(t*t+.25)
    return r
if __name__=='__main__':
    tot=0
    for a,b in ((0,1),(1,3),(3,8),(8,14)):
        tot=tot+integ(a,b); print('tau<',b,2/np.pi*tot)
    L=[]
    for x in xs:
        G=[];ph=[]
        for p,S in ((P1,T[0]),(P2,T[1])):
            t=S(x)[0]; d,D,_=p; G.append(d/2*quad(lambda v:np.exp(v)/D(np.exp(v)),np.log(t),40,limit=200)[0]); ph.append(np.sqrt(2/d)*D(t)**.25)
        L.append(ph[0]*ph[1]*(G[1]-G[0]))
    print('左辺 ',np.array(L))
