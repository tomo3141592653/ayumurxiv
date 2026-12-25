# RN: D=(z^2-1), 地平線 z=1（d=2 の単位）。(D phi')'=l(l+1)phi
import numpy as np, mpmath as mp
from scipy.integrate import solve_ivp
mp.mp.dps=60
def P(l,z): return mp.legendre(l,z)
def dP(l,z): return l*(z*P(l,z)-P(l-1,z))/(z*z-1) if z!=1 else mp.mpf(l*(l+1))/2
# 1) 線形の反例: 全部の l で 0。打ち消しの大きさ = |積分|/絶対値の積分
al=mp.mpf(3)/10; m=2
def dD(z,s=1):
    t=z*z-1; return z*t**m*mp.exp(-t**al*mp.cos(mp.pi*al))*mp.sin(t**al*mp.sin(mp.pi*al))
print('線形の反例 beta=0.6')
for l in (1,2,3,4,5):
    f=lambda y:(lambda t:(lambda z: dD(z)*dP(l,z)**2*t/(2*z))(mp.sqrt(1+t)))(mp.exp(y))   # t=e^y, dz=t dy/(2z)
    N=1200; a,b=mp.mpf(-60),mp.mpf(34); h=(b-a)/N
    v=[f(a+h*i) for i in range(N+1)]; I=h*sum(v); J=h*sum(abs(x) for x in v)
    print(l, mp.nstr(I/J,3))
# 2) 直接の数値: 有限の大きさの変形で k_l を解き、厳密式と比べる
def k_direct(l,dDf,Z=60.):
    D=lambda z:z*z-1+dDf(z)
    def rhs(z,y): return [y[1]/D(z), l*(l+1)*y[0]]
    e=1e-7; d1=2+(dDf(1+1e-6)/1e-6); L=l*(l+1)
    s=solve_ivp(rhs,(1+e,Z),[1+L*e/d1,L*e],rtol=1e-12,atol=1e-14,method='DOP853',dense_output=True)
    z=Z; p,q=s.y[:,-1]/1.0; p0=float(P(l,z)); dp0=float(dP(l,z))*(z*z-1)
    Q=float(mp.re(mp.legenq(l,0,z,type=3))); dQ=float(mp.re(mp.diff(lambda x:mp.legenq(l,0,x,type=3),z)))*(z*z-1)
    det=p0*dQ-Q*dp0; A=(p*dQ-q*Q)/det; B=(p0*q-dp0*p)/det
    from scipy.integrate import quad
    I=quad(lambda x:-dDf(x)*float(dP(l,x))*s.sol(x)[1]/D(x),1+e,min(Z,40),epsabs=1e-13,epsrel=1e-11,limit=400)[0]
    return B/A, I/A   # 恒等式: B = c * 積分
for name,g in (('exp tail',lambda z:0.4*(z-1)*np.exp(-1.5*(z-1))),('符号が変わる',lambda z:0.5*(z-1)*(1-.8*(z-1))*np.exp(-1.5*(z-1)))):
    print(name,[tuple(float('%.6g'%x) for x in k_direct(l,g)) for l in (1,2,3)])
print('l=3 を、係数を読む半径 Z を変えて（直接, 積分）')
for Z in (20.,30.,60.):
    print(Z,[tuple(float('%.7g'%x) for x in k_direct(3,g,Z)) for g in (lambda z:0.4*(z-1)*np.exp(-1.5*(z-1)),lambda z:0.5*(z-1)*(1-.8*(z-1))*np.exp(-1.5*(z-1)))])
