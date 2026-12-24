"""等角凹性 (√u Γ が u=tan^2(θ/4) の凹関数) を、ホログラフィックな角の寄与 a(θ) で確かめる。F=√u a(θ) は凸のはず。
h0 で角の曲線を決める標準の式 (Hirata-Takayanagi 2006 と同じ曲面)。"""
import numpy as np
from mpmath import mp,mpf,quad,sqrt,pi,gamma,tan,sin,cos,log,inf
mp.dps=25
def pt(h):
    """r=ρ, z=ρ h(φ)。面積密度 sqrt(1+h²+h'²)/h²、第一積分 (1+h²)/(h² sqrt(1+h²+h'²)) = sqrt(1+h0²)/h0²。
    h'² = (1+h²)[(1+h²)h0⁴-(1+h0²)h⁴]/((1+h0²)h⁴)、x=h0 sin s とおくと
    (1+x²)h0⁴-(1+h0²)x⁴ = h0⁴ cos²s (1+sin²s(1+h0²)) なので端の平方根が消える。"""
    def f(s,which):
        S=sin(s);x=h*S;R=sqrt((1+x*x)*(1+S*S*(1+h*h))/(1+h*h))   # h' = R cos s / S²
        if which==0: return h*S*S/R                                # dφ
        # dφ·sqrt(1+h²+h'²)/h² - dx/x² （第一積分で sqrt を置き換え）
        return h*S*S/R*(1+x*x)*h*h/(x**4*sqrt(1+h*h))-0 if False else (h*S*S/R)*((1+x*x)*h*h/(x*x*sqrt(1+h*h)))/(x*x)-h*cos(s)/(x*x)
    th=2*quad(lambda s:f(s,0),[0,pi/4,pi/2])
    e=mpf(10)**-6
    a=2*(1/h-quad(lambda s:f(s,1),[e,pi/8,pi/4,pi/2]))
    return th,a
hs=[mpf(10)**(mpf(k)/12) for k in range(-26,27)]
P=[pt(h) for h in hs]; P.sort()
u=[tan(t/4)**2 for t,_ in P]; F=[sqrt(x)*a for x,(t,a) in zip(u,P)]
s=[(F[i+1]-F[i])/(u[i+1]-u[i]) for i in range(len(u)-1)]
print("θ の範囲",mp.nstr(P[0][0],5),mp.nstr(P[-1][0],7)," a(θ→π)/(π-θ)^2=",mp.nstr(P[-1][1]/(pi-P[-1][0])**2,8),"κ=θa→",mp.nstr(P[0][0]*P[0][1],8))
print("割線の傾きが単調増加 =",all(s[i]<s[i+1] for i in range(len(s)-1)),"最小の増分",mp.nstr(min(s[i+1]-s[i] for i in range(len(s)-1)),5))
kap=P[0][0]*P[0][1];sig=P[-1][1]/(pi-P[-1][0])**2
print("ホログラフィ κ/σ =",mp.nstr(kap/sig,6))
xs=np.linspace(.05,1.5,20000);b=16*np.tan(xs/2)*(np.cos(xs)-np.log(np.sin(xs)));print("等角凹性+SSA からの下限 κ/σ >= %.4f (θ=%.3f)"%(b.max(),2*xs[b.argmax()]),"  π^3/6=%.4f"%(np.pi**3/6))
print("既知: 自由スカラー %.3f, 自由ディラック %.3f"%(.0397*256,.0722*128))
import sympy as S
U=S.symbols('u',positive=True);T=4*0
Om=2*S.atan(S.sqrt(U));print("4次元の円錐 √u cos²Ω/sinΩ =",S.simplify(S.sqrt(U)*((1-U)/(1+U))**2*(1+U)/(2*S.sqrt(U)))," 2階微分 =",S.factor(S.diff((1-U)**2/(2*(1+U)),U,2)))
