"""使い方: check_second_order.py <l>（1 か 2）
定理 A の式 (A2): 同じ D で y だけ違う二つの計量の Gamma の比 = 1 + (wR)^2 * 2/((2l+1)A) int w phi chi ds。
D=s(s-1.0)(1+..) は Schwarzschild ではなく RN d=0.7、y2=s、y1=s+山（[1.5,5] の台）。Gemini の例とは別の設定。"""
import sys, numpy as np
from scipy.integrate import solve_ivp, quad
from scipy.special import eval_legendre
d=.7; D=lambda s:(s-1)*(s-1+d)
def bump(s): return .5*((s-1.5)*(5-s)/3.0625)**3 if 1.5<s<5 else 0.
y1=lambda s:s+bump(s); y2=lambda s:s
def Ain2(l,e,y):
    L=l*(l+1); t0=1e-7
    # phi=exp(-i e r*) 地平線で。 phi, j=D phi'。 r* の位相は |Ain| に効かない
    def f(X,Y):
        t=np.exp(X); s=1+t; DD=D(s); return [t*Y[1]/DD, t*(L-e*e*y(s)**4/DD)*Y[0]]
    S=100/e
    Y=np.array([1.,-1j*e*y(1.)**2],complex); X0=np.log(t0)
    for X1 in (np.log(.5),np.log(4.),np.log(S)):
        r=solve_ivp(f,(X0,X1),Y,method='DOP853',rtol=1e-11,atol=1e-15,max_step=.05 if X1<2 else np.inf); Y=r.y[:,-1]; X0=X1
    s=1+S; Y2=y(s)**2; u=y(s)*Y[0]; du=D(s)/Y2*(y(s)*Y[1]/D(s)+Y[0])
    k=np.sqrt(e*e-L/s**2)
    return abs((u+1j*du/k)/2)**2*k/e
def pred(l):
    z=lambda s:1+2*(s-1)/d
    import mpmath as mp
    Q=lambda x: float(mp.legenq(l,0,x,type=3).real)
    # chi_l = (2l+1) A Q_l, (2/d)^? を規格化: P Q の積は 1/((2l+1) z) なので phi chi/((2l+1)A)= (2/d) P Q
    w=lambda s:(y1(s)**4-y2(s)**4)/D(s)
    return 2*quad(lambda s:w(s)*(2/d)*eval_legendre(l,z(s))*Q(z(s)),1.5,5,epsrel=1e-9)[0]
l=int(sys.argv[1]); p=pred(l)
for e in (.04,.02,.01):
    print('l',l,'eps',e,'(比-1)/eps^2 =',round((Ain2(l,e,y2)/Ain2(l,e,y1)-1)/e**2,5),' 予測',round(p,5),flush=True)
