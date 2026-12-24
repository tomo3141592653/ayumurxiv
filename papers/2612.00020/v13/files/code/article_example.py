"""p_r+p_t の山を地平線の近くと遠くに置いたとき、低周波の吸収が同じ面積・温度の RN の何倍になるか"""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import gammaln
d=.5
def shell(a,w,q):   # D''-2 = sig(s) = q * 釣鐘（台 [a-w,a+w]）。∫∫ を細かい格子で
    t=np.linspace(0,a+w-1,40001); s=1+t; u=(s-a)/w
    sig=np.where(abs(u)<1,(1-np.minimum(u*u,1))**3,0.); sig*=q/np.trapezoid(sig,t)
    h=t[1]; I=np.concatenate([[0],np.cumsum((sig[1:]+sig[:-1])/2)*h]); J=np.concatenate([[0],np.cumsum((I[1:]+I[:-1])/2)*h])
    def D(x): return x*(x+d)+np.where(x<t[-1],np.interp(x,t,J),J[-1]+I[-1]*(x-t[-1]))
    return D
def logA(D,l,tm=1e6):
    L=l*(l+1); t0=1e-8       # r=D phi'/phi, 変数 u=log t
    f=lambda u,Y:(lambda t:[ (L-Y[0]**2/D(t))*t, Y[0]/D(t)*t ])(np.exp(u))
    S=solve_ivp(f,(np.log(t0),np.log(tm)),[L*t0,L*t0/d],method='LSODA',rtol=1e-10,atol=1e-12,max_step=.02)
    return S.y[1,-1]-l*np.log(1+tm)
RN=lambda l:gammaln(2*l+1)-2*gammaln(l+1)-l*np.log(d)
D0=lambda x:x*(x+d)
if __name__=='__main__':
    print('検算 RN',[float(logA(D0,l)-RN(l)) for l in (1,4,8)])
    for a,w in ((1.5,.4),(5,.4)):
        D=shell(a,w,.2); print(a,[round(float(np.exp(2*(logA(D0,l)-logA(D,l)))),4) for l in range(1,11)])
