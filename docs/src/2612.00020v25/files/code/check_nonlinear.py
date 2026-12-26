"""線形化なしの式の検算。
(1) (2l+1)(A1-A2)=int (D1-D2) phi1' chi2' ds （RN と、大きく変形した D）
(2) A(k) ~ sqrt(d/2) e^{c k}/sqrt(2 pi k),  k=l+1/2, c=lim(x-log s)
(3) r_l=P_l'Q_l'/(P_1'Q_1') が z で単調減少、端の値 L/2 と 3L/(2(2l+1))
"""
import numpy as np, mpmath as mp
from scipy.integrate import solve_ivp, quad
# t=s-1 での D の形。RN との差は O(1)
def prof(d,g):
    return lambda t: t*(t+d)+g*t**3/(1+t)**3
def reg(D,d,l,tmax=1e7):
    L=l*(l+1); t0=1e-9
    # X=log t; y=log phi, w=D phi'/phi  （大きい l で溢れない形）
    f=lambda X,Y:(lambda t:[t*Y[1]/D(t), t*(L-Y[1]**2/D(t))])(np.exp(X))
    return solve_ivp(f,(np.log(t0),np.log(tmax)),[L*t0/d,L*t0],rtol=1e-11,atol=1e-14,dense_output=True,method='LSODA')
def logA(D,d,l,T=1e7):
    sol=reg(D,d,l,T); return sol.y[0,-1]-l*np.log(1+T) , sol
def dec(D,l,tmax=1e7,t0=1e-9):
    L=l*(l+1)
    # chi=s^{-l-1}: v=-D chi'/chi, 外から内へ
    f=lambda X,Y:(lambda t:[-t*Y[1]/D(t), t*(-L+Y[1]**2/D(t))])(np.exp(X))
    return solve_ivp(f,(np.log(tmax),np.log(t0)),[-(l+1)*np.log(1+tmax),(l+1)*(1+tmax)],rtol=1e-11,atol=1e-14,dense_output=True,method='LSODA')
d1,g1,d2=0.6,5.0,0.4
D1,D2=prof(d1,g1),prof(d2,0.)
for l in (1,2,4):
    a1,s1=logA(D1,d1,l); a2,_=logA(D2,d2,l); c2=dec(D2,l)
    def integ(X):
        t=np.exp(X); lp,w=s1.sol(X); lc,v=c2.sol(X)
        return t*(D1(t)-D2(t))*np.exp(lp+lc)*w/D1(t)*(-v)/D2(t)
    I=quad(integ,np.log(1e-9),np.log(1e7),limit=500,epsabs=1e-12,epsrel=1e-10)[0]
    print('identity l=%d'%l,(2*l+1)*(np.exp(a1)-np.exp(a2)),I)
# (2)
T=1e7; c=quad(lambda X:np.exp(X)/np.sqrt(D1(np.exp(X))),-40,np.log(T),limit=500)[0]-np.log(T)
for l in (5,20,80,200):
    k=l+.5; print('asym l=%d ratio'%l, np.exp(logA(D1,d1,l)[0]-(.5*np.log(d1/2)+c*k-.5*np.log(2*np.pi*k))))
# (3)
mp.mp.dps=60
def PQ(l,z):
    # P', Q' : 超幾何
    P=mp.mpf(l*(l+1))/2*mp.hyp2f1(1-l,l+2,2,(1-z)/2)
    q=lambda x: mp.sqrt(mp.pi)*mp.gamma(l+1)/(mp.gamma(l+mp.mpf(3)/2)*(2*x)**(l+1))*mp.hyp2f1(mp.mpf(l+1)/2,mp.mpf(l+2)/2,l+mp.mpf(3)/2,1/x**2)
    return P*mp.diff(q,z)
zs=[1+mp.mpf(10)**e for e in np.linspace(-6,3,28)]
for l in (2,3,5,10):
    r=[PQ(l,z)/PQ(1,z) for z in zs]; L=l*(l+1)
    print('ratio l=%d'%l,'dec',all(r[i]>r[i+1] for i in range(27)),mp.nstr(r[0],8),L/2,mp.nstr(r[-1],8),1.5*L/(2*l+1))
    N=[(z*z-1)**1.5*-PQ(l,z) for z in zs]; print('   p^{3/2}M_l inc',all(N[i]<N[i+1] for i in range(27)))
