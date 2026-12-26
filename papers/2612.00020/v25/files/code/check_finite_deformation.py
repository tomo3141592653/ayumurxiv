"""Finite deformation D^[B] of D_0=(s-1)s: X_l=log(A_l[D]/A_l[D_0]), ratio X_2/X_1 -> sqrt(3) < 9/5.
Series at the horizon, exact transfer on the flat part, two ODE solvers outside."""
import numpy as np
from math import comb, log, sqrt
from scipy.integrate import solve_ivp
def start(L, n=60):            # D=t-t^2+t^3/3, phi=sum a_k t^k: (D phi')'=L phi, evaluated at t=0.4
    a=[1.0]
    for k in range(n):         # coefficient of t^k: (k+1)[(k+1)a_{k+1}-k a_k+(k-1)a_{k-1}/3]=L a_k
        a.append((L*a[k]/(k+1)+k*a[k]-(k-1)*(a[k-1] if k else 0)/3)/(k+1))
    t=.4; p=sum(c*t**k for k,c in enumerate(a)); d=sum(k*c*t**(k-1) for k,c in enumerate(a) if k)
    return p,(t-t*t+t**3/3)*d
def logA(l,B,method='DOP853',X=2000.):
    L=l*(l+1); c=1/3; o=dict(method=method,rtol=1e-11,atol=1e-13)
    D1=lambda t:(1-(1-t)**3)/3
    v,q=solve_ivp(lambda t,y:[y[1]/D1(t),L*y[0]],(.4,1),start(L),**o).y[:,-1]
    k=sqrt(L/c); e=np.exp(-2*k*B); ch,sh=(1+e)/2,(1-e)/2      # factor exp(kB) taken out
    v,q=v*ch+q/(c*k)*sh, c*k*v*sh+q*ch
    D3=lambda x:c+x*x-2*x-2*np.expm1(-x)
    # u=log phi, w=J/phi: u'=w/D, w'=L-w^2/D
    f=lambda x,y:[y[1]/D3(x),L-y[1]**2/D3(x)]
    def at(X):
        u=solve_ivp(f,(0,X),[log(v),q/v],**o).y[0,-1]; return u-l*log(X)
    a,b,d=at(X),at(2*X),at(4*X)         # remove the 1/X and 1/X^2 terms
    r1,r2=2*b-a,2*d-b
    return k*B+(4*r2-r1)/3
for m in ('DOP853','Radau'):
    print(m); base={l:log(comb(2*l,l)) for l in (1,2)}
    for B in (0,.5,1,2,4,8,16,32,128,1024):
        x=[logA(l,B,m,500. if m=='Radau' else 2000.)-base[l] for l in (1,2)]
        print(f'B={B:<6} X1={x[0]:.6f} X2={x[1]:.6f} ratio={x[1]/x[0]:.6f}')
print('sqrt3',sqrt(3))
