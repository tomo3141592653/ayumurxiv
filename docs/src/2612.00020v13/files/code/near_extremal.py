"""温度 d→0 と周波数 ω→0 の同時極限。D=t(t+d)(1+b/(1+t)^2), t=s-1, y=s, g=D_*''(1)/2=1+b。
予想: ν(ν+1)=ℓ(ℓ+1)/g として A_ℓ∝d^{-ν}、q=ω/(g d) を固定した極限で
Γ_ℓ/(4ω^{2ℓ+2}/([(2ℓ+1)!!]^2 A_ℓ^2)) → |Γ(ν+1-2iq)/(Γ(ν+1)Γ(1-2iq))|^2"""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import gamma
def run(b,l):
    g=1+b;L=l*(l+1);nu=-.5+np.sqrt(.25+L/g); prev=None
    df=1
    for k in range(1,2*l+2,2): df*=k
    print(f'b={b} l={l} g={g} nu={nu:.5f}')
    for d in (1e-2,1e-3,1e-4):
        D=lambda t:t*(t+d)*(1+b/(1+t)**2)
        # 静的: x=log t, φ と P=Dφ'
        t0=1e-7*d
        f=lambda x,Y:[Y[1]*np.exp(x)/D(np.exp(x)),L*Y[0]*np.exp(x)]
        X=np.log(1e6); r=solve_ivp(f,(np.log(t0),X),[1,L*t0],rtol=1e-10,atol=1e-30,method='DOP853').y[:,-1]; A=r[0]/np.exp(l*X)
        s='' if prev is None else f'slope {np.log10(A/prev):.5f}'
        prev=A; out=[]
        for q in (.2,.5,1.):
            w=q*g*d
            def h(x,Y):
                t=np.exp(x);DD=D(t);return [Y[1]*t/DD,(L-w*w*(1+t)**4/DD)*Y[0]*t]
            T=150/w
            Y=solve_ivp(h,(np.log(t0),np.log(T)),[1+0j,-1j*w],rtol=1e-9,atol=1e-30,method='DOP853').y[:,-1]
            y=1+T; psi=y*Y[0]; dpsi=(Y[1]/y+Y[0]*D(T)/y**2)   # d/dr* = (D/y^2)d/ds
            a=(psi+1j*dpsi/w)/2; G=1/abs(a)**2
            out.append((G*df**2*A**2/(4*w**(2*l+2)), abs(gamma(nu+1-2j*q)/gamma(nu+1)/gamma(1-2j*q))**2))
        print(f' d={d:g} A={A:.5g} {s}  '+'  '.join('%.4f/%.4f'%o for o in out))
if __name__=='__main__':
    for b,l in ((0,1),(.5,1),(-.4,1),(.5,2)): run(b,l)
