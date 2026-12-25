"""対数安定性の証明で使う恒等式の検算。h=(z-1)^2 z^-4 を例にする。"""
import numpy as np
from scipy.special import eval_jacobi as J, eval_legendre as P
from scipy.integrate import quad
h=lambda z:(z-1)**2/z**4
K=lambda z,a:((2-a)*z*z-a*(2*a-1))/(8*(1-a)**1.5*(z*z-a)**2.5)
rho=lambda a:quad(lambda w:h(1/w)*K(1/w,a)/w**2,0,1,epsabs=1e-13,limit=200)[0]
# a=1-u^2, Gauss-Legendre
x,w=np.polynomial.legendre.leggauss(120); u=(x+1)/2; w=w/2; a=1-u*u; W=2*u*w; R=np.array([rho(v) for v in a])
C=[float(np.sum(W*(1-P(l,2*a-1))*R)) for l in range(12)]
for k in (0,3,8):
    print('差分 k',k,C[k+1]-C[k],2*np.sum(W*(1-a)*J(k,1,0,2*a-1)*R))
    A=lambda n,al:((n+al)/(2*n+al+1),(n+1)/(2*n+al+1))
    p,q=A(k,3); c0=p*A(k,2)[0]; c1=-p*A(k,2)[1]-q*A(k+1,2)[0]; c2=q*A(k+1,2)[1]
    b=np.sum(W*(1-a)**3*R*np.sqrt(2*k+4)*J(k,3,0,2*a-1))
    print('  b_k',b,np.sqrt(2*k+4)/2*(c0*(C[k+1]-C[k])+c1*(C[k+2]-C[k+1])+c2*(C[k+3]-C[k+2])),' |c|の和',c0-c1+c2,
          ' 正規化',np.sum(W*(1-a)**3*(2*k+4)*J(k,3,0,2*a-1)**2))
F=lambda v:quad(lambda t:h(1/t)*(1/t**2-v)**-1.5/t**2,0,1)[0]
print('int rho =',quad(rho,0,.4)[0],' aF/(4 sqrt(1-a)) =',.4*F(.4)/4/np.sqrt(.6))
