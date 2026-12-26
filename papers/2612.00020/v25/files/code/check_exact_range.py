"""Section "What finitely many multipoles can decide": the integral formulas for M_l and Phi_l, the l<=3 region,
and which corrections of Schwarzschild can be imitated by a source with p_r+p_t of one sign."""
import numpy as np
from numpy.polynomial import legendre as Lg
from scipy.optimize import linprog, brentq
from scipy.integrate import quad
xg,wg=Lg.leggauss(300); b=(xg+1)/2; wb=wg/2; a=1-b*b; NL=8; ell=np.arange(1,NL+1)
B=np.array([Lg.legval(1-2*b*b,Lg.legder([0]*l+[1])) for l in ell])
def M(z): z=np.atleast_1d(z)[:,None]; return (B[:,None]*a*(z*z-a)**-1.5*wb).sum(-1)
def Phi(u): u=np.atleast_1d(u)[:,None]; return (B[:,None]*(a/(u+np.sqrt(u*u-a)))*wb).sum(-1)
# 1. formulas against P_l' Q_l' and against int (z-u) M_l dz
Q0=lambda z:.5*np.log((z+1)/(z-1))
Q1p=lambda z:Q0(z)-z/(z*z-1)
Q2p=lambda z:3*z*Q0(z)-(3*z*z-1)/2/(z*z-1)-1.5
for z in (1.1,1.7,4.): print('M1,M2 relative error',M(z)[0,0]/-Q1p(z)-1, M(z)[1,0]/(-3*z*Q2p(z))-1)
for l in (1,3): print('Phi error',quad(lambda t:(1/t-1.3)*M(1/t)[l-1,0]/t**2,0,1/1.3,epsabs=1e-12)[0]-Phi(1.3)[l-1,0])
print('Phi_l(1)',Phi(1.)[:,0])
# 2. sign of the determinants (Chebyshev system), random points
rng=np.random.default_rng(0)
for name,F,lo in (('M',M,1.05),('Phi',Phi,1.0)):
    for n in (2,3,4):
        ds=[np.linalg.det(F(np.sort(1/rng.uniform(.05,1/lo,n))[::-1])[:n].T) for _ in range(300)]
        print(name,n,'min determinant',min(ds))
# 3. corrections
H2={'L3':lambda s:24*(9*s-13)/s**7,'sGB':lambda s:16*(s-1)*(2*s*s+3*s+4)/s**7,
    'L4':lambda s:-288*(14*s-15)/s**10,'charge x->0':lambda s:8*(s-1)/s**5}
v=b; w=wb
lim=3*ell*(ell+1)/(2*(2*ell+1))
vg=np.linspace(0,1,4001)[1:]
P=Phi(1/vg); G=np.c_[lim,P/P[0]]
for n,f in H2.items():
    C=(Phi(1/v)*f((1/v+1)/2)*w/v**2).sum(1); c=C/C[0]
    out=[]
    for N in range(2,NL+1):
        A=G[1:N]; k=A.shape[1]; o=-np.ones((N-1,1))
        r=linprog(np.r_[np.zeros(k),1],A_ub=np.block([[A,o],[-A,o]]),b_ub=np.r_[c[1:N],-c[1:N]],
                  A_eq=[np.r_[np.ones(k),0]],b_eq=[1],method='highs'); out.append(f'{r.fun:.1e}')
    print(n,'ratios',np.round(c[1:4],5),'misfit N=2..8',out)
    if 1.8<c[1]<2:
        u=brentq(lambda t:(lambda q:q[1,0]/q[0,0])(Phi(1/t))-c[1],1e-3,1.); q=Phi(1/u)[:,0]
        print('   C3/C1 allowed: %.5f .. %.5f, actual %.5f; Hankel bound %.5f'%(q[2]/q[0],(15*c[1]-9)/7,c[2],1-5*c[1]/3+10*c[1]**2/9))
