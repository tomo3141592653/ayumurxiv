"""Γ_ℓ [(2ℓ+1)!!]^2 A_ℓ^2/(4ω^{2ℓ+2}) と Φ_ν(ω/2πT) の比が、ω/T によらず ω,T→0 で 1 に近づくか。
D=t(t+d/g)(1+b/(1+t)^2), g_d=D''(1)/2 を使う。y(s) は s と違うもの（y=s+c(1-1/s)）でも試す。"""
import numpy as np, sys
from concurrent.futures import ProcessPoolExecutor
from scipy.integrate import solve_ivp
from scipy.special import loggamma
def one(a):
    b,l,c,d,q=a; L=l*(l+1); e=d/(1+b)
    D=lambda t:t*(t+e)*(1+b/(1+t)**2)
    gd=(1+b)-2*b*e           # D''(1)/2 = (1+b) + e*(-2b)
    nu=-.5+np.sqrt(.25+L/gd); w=q*d; t0=1e-8*min(d,w)
    Y=lambda t:1+t+c*(1-1/(1+t))
    kw=dict(method='DOP853',atol=1e-30)
    X=np.log(1e7); A=solve_ivp(lambda x,v:[v[1]*np.exp(x)/D(np.exp(x)),L*v[0]*np.exp(x)],(np.log(t0),X),[1,L*t0],rtol=1e-10,**kw).y[0,-1]/np.exp(l*X)
    def h(x,v):
        t=np.exp(x);DD=D(t);return [v[1]*t/DD,(L-w*w*Y(t)**4/DD)*v[0]*t]
    T=100/w; v=solve_ivp(h,(np.log(t0),np.log(T)),[1+0j,-1j*w],rtol=1e-9,**kw).y[:,-1]
    y=Y(T); dy=1+c/(1+T)**2; psi=y*v[0]; dp=v[1]/y+v[0]*dy*D(T)/y**2
    # 端の補正: L/r^2 の1次
    G=1/abs((psi+1j*dp/w)/2)**2
    df=np.prod(np.arange(1,2*l+2,2.)); lhs=np.log(G)+2*np.log(df*A)-np.log(4)-(2*l+2)*np.log(w)
    rhs=2*np.real(loggamma(nu+1-2j*q)-loggamma(nu+1)-loggamma(1-2j*q))
    return a,np.exp(lhs-rhs)
if __name__=='__main__':
    J=[(b,l,c,m/max(1,q),q) for b,l,c in((.5,1,0),(-.4,1,.7),(.5,2,0)) for q in(.05,1,10,40) for m in(1e-2,1e-3,1e-4)]
    with ProcessPoolExecutor(3) as ex: R=list(ex.map(one,J))
    for i in range(0,len(R),3): print('b=%g l=%d c=%g q=%g'%(*R[i][0][:3],R[i][0][4]),' max(ω,d)=1e-2,-3,-4 比:',['%.5f'%r[1] for r in R[i:i+3]])
