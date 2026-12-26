"""減衰の仮定を緩めると一意性が壊れる例。D1 を途中で細く絞り、l0 in (-1/2,0) に束縛状態を作る。
m = 1 - g (2/d) phi0 int phi0 / (1+g (2/d) int phi0^2),  ds2 = m^2 ds,  D2(s2)=D1 m^4。
A_l[D2]=A_l[D1]（l>=1）かつ D2 != D1 になるはず。"""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
d=1.
def D1(t):
    X=np.log(t) if t>0 else -99
    p=np.exp(-((X-np.log(12))/1.0)**8)      # s-1 ~ 4..33 で 1/40 に絞る。遠方では D1=t(t+1)
    return t*(t+d)*(1-.975*p)
T=1e8
def grow(l,T=T):                            # l0 の探索: s^{l} の係数の符号
    L=l*(l+1)
    f=lambda X,Y:(lambda t:[t*Y[1]/D1(t),t*L*Y[0]])(np.exp(X))
    Y=solve_ivp(f,(np.log(1e-9),np.log(T)),[1,L*1e-9],method='LSODA',rtol=1e-11,atol=1e-14,max_step=.05).y[:,-1]
    return Y[1]+(l+1)*T*Y[0]                # 減衰解 s^{-l-1} の成分を消した量
ls=np.linspace(-.49,-.02,25); g=[grow(l) for l in ls]
i=[i for i in range(24) if g[i]*g[i+1]<0]; l0=brentq(grow,ls[i[0]],ls[i[0]+1],xtol=1e-13)
print('束縛状態 kappa0 =',l0+.5)
L0=l0*(l0+1); gam=.05; Tm=3e4
def run(l,gam):
    L=l*(l+1)
    def f(X,Y):
        t=np.exp(X); p0,j0,I,J,s2,ph,j=Y; m=1-gam*(2/d)*p0*I/(1+gam*(2/d)*J); D=D1(t)
        return [t*j0/D,t*L0*p0,t*p0,t*p0*p0,t*m*m,t*j/(D*m*m),t*L*ph*m*m]
    t0=1e-9; r=solve_ivp(f,(np.log(t0),np.log(Tm)),[1,L0*t0,t0,t0,1+t0,1,L*t0],method='LSODA',rtol=1e-11,atol=1e-13,max_step=.05,dense_output=True)
    return r
for l in (1,2,3):
    out=[]
    for gm in (0,gam):
        r=run(l,gm); Y=r.sol(np.log(Tm)); Y2=r.sol(np.log(Tm/10))
        # 先頭の誤差 1/s を消す外挿はせず、二つの半径の値を並べる
        out.append((Y2[5]/Y2[4]**l,Y[5]/Y[4]**l))
    print('l',l,'A[D1] (s=3e3,3e4)',out[0],' A[D2]',out[1],' 比',out[1][1]/out[0][1])
r=run(1,gam); 
from numpy import interp
for t in (1.,5.,20.,100.,1000.):
    Y=r.sol(np.log(t)); m=1-gam*2/d*Y[0]*Y[2]/(1+gam*2/d*Y[3]); s2=Y[4]
    print('s=%.4f  D2/D1 = %.5f'%(s2,D1(t)*m**4/D1(s2-1)))
