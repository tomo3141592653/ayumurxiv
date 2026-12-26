"""Holes with a minimally coupled scalar and the axial amplitudes of Schwarzschild (R=1, sig=1/r, x common, d/dx=-sig sqrt(1-sig) d/dsig):
r~=N^(3/4)/(sig K), f~=(1-sig) N^(1/2)/K^2.  Checks: (0) the identity (h_x/w)_x + 2h/w = 2 r^2 (h/w)(G^th_th-G^t_t),
(1) e+p_t=0, (2) r~ increasing and e+p_r>0 for all a>0 (coefficients in a and the Bernstein basis), (3) mass, (4) b_l."""
import sympy as sp, numpy as np
from math import comb
from scipy.integrate import solve_ivp
s,a,t=sp.symbols('s a t',positive=True)
# (0) in r with general f,g : G^t_t=(r g'+g-1)/r^2, G^th_th from the Einstein tensor
r=sp.symbols('r',positive=True); f,g=[sp.Function(n)(r) for n in 'fg']
nu=sp.log(f)/2; n1=nu.diff(r)
Gtt=(r*g.diff(r)+g-1)/r**2; Gthth=g*(n1.diff(r)+n1**2+n1/r)+g.diff(r)/2*(n1+1/r)
X=lambda F:r*sp.sqrt(g)*F.diff(r)
h=f/r**2; w=sp.sqrt(f)/r**3
# 16 pi r^2 (e+p_t) = 2 r^2 (G^th_th-G^t_t)
print('identity:',sp.simplify((X(X(h)/w)+2*h/w-2*r**2*(h/w)*(Gthth-Gtt))/(h/w)))
sch={f:1-1/r,g:1-1/r}; print('G for Schwarzschild:',[sp.simplify(e.subs(sch).doit()) for e in (Gtt,Gthth)])
N=1+4*a*s-6*a*s**2+a*(2+a/(1+a))*s**3-a**2*s**4/(1+a); K=1+a*(2*s-s**2)
# (1) h~=s^2(1-s)/N, w~=s^3 sqrt(1-s) K^2/N^2
D=lambda F:-s*sp.diff(F,s)      # d/dx = sqrt(1-s) D
ht=s**2*(1-s)/N; wt=s**3*K**2/N**2   # w~/sqrt(1-s)
v=D(ht)/wt                            # h_x/w
print('e+p_t = 0:',sp.simplify(sp.together(D(v)+2*ht/wt/(1-s)))==0)
# consistency r~,f~ : h~=f~/r~^2, w~=sqrt(f~)/r~^3 hold by exponents.
rho=s*K; A=sp.expand(sp.diff(rho,s)*N-sp.Rational(3,4)*rho*sp.diff(N,s))   # (1/r~)_s = A N^(-7/4)
B=sp.expand(sp.together((sp.diff(A,s)*N-sp.Rational(5,4)*sp.diff(N,s)*A)))  # e+p_r ~ (sqrt(N)(1/r~)_s)_s = B N^(-9/4)
def bern(P,name):
    P=sp.Poly(sp.numer(sp.together(P)),s); n=P.degree(); c=P.all_coeffs()[::-1]
    for m in (n,n+4,n+10,n+20):
        b=[sp.expand(sum(sp.Rational(sp.binomial(k,i),sp.binomial(m,i))*(c[i] if i<=n else 0) for i in range(k+1))) for k in range(m+1)]
        ok=all(min(sp.Poly(e,a).all_coeffs() or [0])>=0 for e in b if e!=0)
        if ok: break
    print(name,'> 0 on (0,1) for all a>0:',ok,'degree',m)
bern(N,'N'); bern(A,'r~ increasing'); 
print('B =',sp.factor(B)); 
# B = 15 a s (1+2as-as^2) Q/(16(1+a)^2), Q = sum a^j c_j(s); each c_j >= 0 on [0,1] (Bernstein coefficients)
Q=sp.expand(sp.cancel(B*16*(1+a)**2/(15*a*s*(1+2*a*s-a*s**2))))
def bmin(P,m):
    c=sp.Poly(P,s).all_coeffs()[::-1]; return min(sum(sp.Rational(sp.binomial(k,i),sp.binomial(m,i))*c[i] for i in range(min(k,len(c)-1)+1)) for k in range(m+1))
print('e+p_r > 0, all a>0: min Bernstein coefficients of c_j:',[bmin(c,16) for c in sp.Poly(Q,a).all_coeffs()],[sp.factor(c) for c in sp.Poly(Q,a).all_coeffs()])
# double commutation with psi_0, psi_1 : C0=3a, C1=-4a/(1+a)
C0,C1=3*a,-4*a/(1+a); G0=(1-s**3)/3; G01=-s**2*(1-s)/2; G1=sp.Rational(2,9)*((1-sp.Rational(3,2)*s)**3+sp.Rational(1,8))
det=(1+C0*G0)*(1+C1*G1)-C0*C1*G01**2; num=s*(1+C1*G1)-C1*(1-sp.Rational(3,2)*s)*G01
print('det/N =',sp.simplify(det/N),'  psi0~ N/(sig K) =',sp.simplify(num/det*N/(s*K)))
# scalar: 8 pi Phi_sig^2 = 2 N^(1/4)/(sig K) (sqrt(N)(1/r~)_sig)_sig ; 16 pi U = (2 - (r~^2)_{r* r*}/f~)/r~^2, d/dr* = sqrt(h~) d/dx
rt=N**sp.Rational(3,4)/(s*K); ft=(1-s)*sp.sqrt(N)/K**2
# with N^(1/2) taken out by hand: (r~^2)_{r*} = -s^2(1-s) N^(-1/2) (r~^2)_sig =: R1 (rational)
M2=1/(s*K)**2; R1=-s**2*(1-s)*(N*sp.diff(M2,s)+sp.Rational(3,2)*sp.diff(N,s)*M2)
Ur=sp.cancel(sp.together(2+s**2*K**2*sp.diff(R1,s)/N))*s**2*K**2/(16*sp.pi); U=Ur*N**sp.Rational(-3,2)
P2=2*B/(N**2*s*K)/(8*sp.pi)
print('Phi_sig^2 formula:',sp.cancel(P2-15*a*(1+2*a*s-a*s**2)*Q/(64*sp.pi*(1+a)**2*N**2*K)))
nu_,de_=sp.fraction(sp.cancel(Ur)); k=min(m[0] for m in sp.Poly(nu_,s).monoms()); print('U = c sig^%d, c ='%k,sp.factor(sp.Poly(nu_,s).coeff_monomial(s**k)/de_.subs(s,0)))
# independent: Einstein tensor in the coordinate r~ : 8 pi (e+p_r) = g/r (log(f/g))', numerically at a=1/3
import mpmath as mp
def chk(av,y):
    L=lambda e:sp.lambdify(s,e.subs(a,av),'mpmath'); R,F=L(rt),L(ft); G=lambda z:(z*mp.sqrt(1-z)*mp.diff(R,z)/R(z))**2
    dr=lambda H:mp.diff(H,y)/mp.diff(R,y); lhs=G(y)/R(y)*dr(lambda z:mp.log(F(z)/G(z)))
    rhs=8*mp.pi*L(P2)(y)/mp.diff(R,y)**2*G(y); gt=(R(y)*dr(G)+G(y)-1)/R(y)**2; gr=G(y)*(1+R(y)*dr(lambda z:mp.log(F(z))))/R(y)**2-1/R(y)**2
    return [mp.nstr(q,6) for q in (lhs/rhs-1,-(gt+gr)/(16*mp.pi)/L(U)(y)-1)]
print('direct check of e+p_r and U:',chk(sp.Rational(1,3),mp.mpf('.4')),chk(1,mp.mpf('.8')))
S=sp.expand(sp.cancel(-Ur/(s**2*K**2)*(16*sp.pi)/s**3*2*(1+a)*K**2*N/(3*a)*(1)))
print('U r~^2 = -3 a sig^3 S/(32 pi (1+a) K^2 N), min Bernstein coefficients of S_j:',[bmin(c,5) for c in sp.Poly(S,a).all_coeffs()],sp.Poly(S,a).all_coeffs())
# zeros of F in [1/2,3/2) for f=g=(1-1/y)(1-q0/y) (e+p_t has the sign of q0): growing coefficient of v at kappa
def grow(k,q0):
    m=k*k-2.25
    def F(T,Y): z=np.tanh(T); y=1-z*z; W=y**3*z*np.sqrt(1-q0*y); j=2/np.sqrt(1-q0*y); return [j*Y[1]/W,j*m*W*Y[0]]
    z0=1e-5; e=1e-6; Y=solve_ivp(F,(z0,np.arctanh(np.sqrt(1-e))),[1+m*z0*z0/(1-q0),m*z0*z0],method='DOP853',rtol=1e-11,atol=1e-15).y[0,-1]
    return Y*e**(k+1.5)
from scipy.optimize import brentq
for q0 in (.5,.1,-.1):
    ks=np.linspace(.5,1.45,20); g=[grow(k,q0) for k in ks]; z=[brentq(grow,ks[i],ks[i+1],args=(q0,)) for i in range(19) if g[i]*g[i+1]<0]
    print('q0',q0,'zeros of F in (1/2,3/2):',z)
print('1/r coefficient, 2M =',sp.simplify(1-sp.series(1,s).removeO()-sp.diff(((1-s)*sp.sqrt(N)/K**2),s).subs(s,0)),' R~ =',sp.simplify((N**sp.Rational(3,4)/K).subs(s,1)))
def amp(l,av):
    Nn,Kn=[sp.lambdify(s,e.subs(a,av)) for e in (N,K)]; m=(l-1)*(l+2)
    W=lambda y,z:y**3*z*(Kn(y)/Nn(y))**2*Rt**2          # w2 R~^2, normalised v=1 at the horizon
    Rt=1/(1+av)
    def F(T,Y): z=np.tanh(T); y=1-z*z; q=W(y,z); return [2*Y[1]/q,2*m*q*Y[0]]
    o=[]
    for e in (4e-5,2e-5,1e-5):
        z0=1e-5; y=1-z0*z0
        Y=solve_ivp(F,(z0,np.arctanh(np.sqrt(1-e))),[1+m*z0*z0,m*z0*W(y,z0)],method='DOP853',rtol=1e-12,atol=1e-15).y[0,-1]
        o.append(Y*Rt*(Nn(e)**.75/(e*Kn(e)))**(-l-2))
    p,q=2*o[1]-o[0],2*o[2]-o[1]; return (4*q-p)/3
for av in (-.2,.1,1/3,1): 
    y=np.linspace(1e-6,1-1e-9,200001); Nn,Kn=[sp.lambdify(s,e.subs(a,av)) for e in (N,K)]
    hm=(y*y*(1-y)/Nn(y)).max(); Bn=sp.lambdify(s,B.subs(a,av))(y)
    print('a=%.3f'%av,'b_l/b_l(Schw)-1:',['%.1e'%(amp(l,av)/comb(2*l,l-2)-1) for l in (2,3,4)],'shadow %+.2f%%'%(100*((hm*6.75)**-.5-1)),'min e+p_r sign',Bn.min()>-1e-12)
