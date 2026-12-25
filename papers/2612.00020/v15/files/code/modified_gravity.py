"""First-order profiles D(s) and responses C_l for corrections of the Schwarzschild metric.
ds^2 = -N^2 f dt^2 + dr^2/f + r^2 dOmega^2, action sqrt(-g)(R + e L).  Horizon radius 1.
The metric corrections are derived here from the reduced action (nothing is quoted)."""
import sympy as sp, mpmath as mp
r,e=sp.symbols('r e',positive=True)
N,f=sp.Function('N')(r),sp.Function('f')(r)
A=N**2*f
# curvature components R^{ab}_{ab} in the orthonormal frame
a=sp.simplify(-(sp.sqrt(f)*sp.diff(sp.sqrt(f)*sp.diff(N*sp.sqrt(f),r),r))/(N*sp.sqrt(f))) # tr
b=-f*sp.diff(A,r)/(2*r*A)   # t,theta
c=-sp.diff(f,r)/(2*r)       # r,theta
k=(1-f)/r**2                # theta,phi
Rs=2*a+4*b+4*c+2*k
Rt,Rr,Rth=a+2*b,a+2*c,b+c+k
Ric2=Rt**2+Rr**2+2*Rth**2
Riem2=4*(a**2+2*b**2+2*c**2+k**2)
GB=sp.simplify(Rs**2-4*Ric2+Riem2)
I1=8*(a**3+2*b**3+2*c**3+k**3)     # R_ab^cd R_cd^ef R_ef^ab
f0=1-1/r
def el(L,q):
    return sp.diff(L,q)-sp.diff(sp.diff(L,sp.diff(q,r)),r)+sp.diff(sp.diff(L,sp.diff(q,r,2)),r,2)
def back(x): return sp.simplify(x.subs({N:1+0*r,f:f0}).doit())
def correct(L):
    """L: correction Lagrangian (without sqrt g).  Returns f1, N1 with f1(1)=0, N1(oo)=0."""
    LL=N*r**2*L
    EN,Ef=back(el(LL,N)),back(el(LL,f))
    # 2(r(1-f))' N + e LL :  -2(r f1)' + EN = 0,   2 r N1' + Ef = 0
    f1=sp.integrate(sp.expand(EN/2),(r,1,r))/r
    N1=sp.integrate(sp.expand(-Ef/(2*r)),r); N1=N1-sp.limit(N1,r,sp.oo)
    return sp.factor(f1),sp.factor(N1)
def profile(f1,N1):
    s=sp.symbols('s',positive=True)
    S1=sp.integrate(sp.expand(N1),(r,1,r))           # s = r + e S1
    D1=sp.expand(r**2*(f1+2*N1*f0))-sp.diff(r**2*f0,r)*S1  # D(s)=s(s-1)+e D1(s)
    dd=sp.diff(D1,r).subs(r,1)                       # change of d
    return sp.factor(sp.simplify(D1-dd*(r-1))),sp.simplify(dd)
def C(H,ls=(1,2,3,4,5)):
    mp.mp.dps=30; h=sp.lambdify(r,-4*H,'mpmath'); out=[]
    for l in ls:
        P=lambda z:l*(z*mp.legendre(l,z)-mp.legendre(l-1,z))/(z*z-1)
        def Qd(z):   # Q_l' from the hypergeometric form
            F=lambda w:mp.sqrt(mp.pi)*mp.gamma(l+1)/mp.gamma(l+1.5)/(2*w)**(l+1)*mp.hyp2f1((l+1)/mp.mpf(2),(l+2)/mp.mpf(2),l+mp.mpf(3)/2,1/w**2)
            return (l*(z*F(z)-(F(z)*0+ (F0(z) if l==1 else G(l-1,z)))))/(z*z-1)
        F0=lambda z:mp.log((z+1)/(z-1))/2
        def G(n,w): return mp.sqrt(mp.pi)*mp.gamma(n+1)/mp.gamma(n+1.5)/(2*w)**(n+1)*mp.hyp2f1((n+1)/mp.mpf(2),(n+2)/mp.mpf(2),n+mp.mpf(3)/2,1/w**2)
        g=lambda z:-h((z+1)/2)*P(z)*Qd(z)
        out.append(mp.quad(lambda u:g(1/u)/u**2,[mp.mpf(10)**-8,.05,.2,.5,.8,.95,1-mp.mpf(10)**-9]))
    return out
if __name__=='__main__':
    print('GB*sqrtg total derivative check', sp.simplify(back(el(N*r**2*GB,N))),sp.simplify(back(el(N*r**2*GB,f))))
    th={}
    th['Riem^3']=I1
    # shift-symmetric scalar: L = -(phi')^2 f/2 + phi GB  (e = alpha^2); regular solution:
    # r^2 f phi' = -int_1^r r^2 GB
    G0=back(GB); ph1=sp.simplify(-sp.integrate(sp.expand(r**2*G0),(r,1,r))/(r**2*f0))
    ph=sp.integrate(sp.expand(sp.cancel(ph1)),r)
    th['scalar-GB']=-(ph1)**2*f/2+ph*GB
    th['Riem2^2']=Riem2**2
    th['R Riem2 (removable by a field redefinition)']=Rs*Riem2
    for n,L in th.items():
        f1,N1=correct(L); H,dd=profile(f1,N1)
        cs=C(H); print(n,'\n f1',f1,' N1',N1,'\n dT/T',dd,' H',H,"\n H''",sp.factor(sp.diff(H,r,2)))
        print(' C',[mp.nstr(x,8) for x in cs],' C/C1',[mp.nstr(x/cs[0],7) for x in cs])
