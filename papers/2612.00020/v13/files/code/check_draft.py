"""平田さんの原稿 absorption-v0.tex の式を、原稿のコードを使わずに検算する。"""
import sympy as sp, mpmath as mp
z,a,x,e,y,s,t=sp.symbols('z a x e y s t',positive=True)
# 1. 核の恒等式  -P'Q' = int (1-P(2a-1)) K da   （高精度の数値）
mp.mp.dps=40
def P(l,v): return mp.legendre(l,v)
def dP(l,v): return mp.diff(lambda u:mp.legendre(l,u),v)
def Q(l,v):
    p=sp.legendre(l,z); q=p*sp.log((z+1)/(z-1))/2-sum(sp.legendre(k-1,z)*sp.legendre(l-k,z)/k for k in range(1,l+1))
    return q
def K(zz,aa): return ((2-aa)*zz**2-aa*(2*aa-1))/(8*(1-aa)**1.5*(zz**2-aa)**2.5)
for l in (1,2,3,5):
    qp=sp.lambdify(z,sp.diff(Q(l,z),z),'mpmath'); pp=sp.lambdify(z,sp.diff(sp.legendre(l,z),z),'mpmath')
    for zz in (mp.mpf('1.1'),mp.mpf(2),mp.mpf(7)):
        # a=1-u^2
        r=mp.quad(lambda u:2*u*(1-P(l,1-2*u*u))*K(zz,1-u*u),[mp.mpf("1e-14"),.01,.1,.3,.6,1])
        print('kernel',l,zz,mp.nstr(r+pp(zz)*qp(zz),5))
# 2. 展開 C3 と不等式
m0,m1,m2=sp.symbols('m0:3')
for l in (1,2,3):
    q=sp.Poly(sp.cancel((1-sp.legendre(l,2*a-1))/(1-a)),a); print('moments',l,q.all_coeffs()[::-1])
C1,C2,C3=2*m0,6*m1,2*m0-10*m1+20*m2
print('hankel',sp.expand(9*C1*C3-9*C1**2+15*C1*C2-10*C2**2-360*(m0*m2-m1**2)))
# 3. SH の計量 -> D
M2=1+x+e*(-1+sp.Rational(3,5)*x)  # 2M/R
f=1-M2/y+x/y**2+e*(-2/y**4+M2/y**5-sp.Rational(2,5)*x/y**6)
print('f(1)',sp.expand(f.subs(y,1)).coeff(e,0),sp.simplify(sp.series(f.subs(y,1),e,0,2).removeO()))
W=1+e/y**4
sy=y+e/3*(1-y**-3); D=y**2*f
xb=x-e*(1-x)
H=-2*(s-1)**3/(15*s**4)*((5-3*x)*s**2+(5-4*x)*s-3*x)
rhs=(sy-1)*(sy-xb)+e*H.subs(s,y)
print('D check',sp.simplify(sp.diff(sp.expand(D-rhs),e).subs(e,0)),sp.simplify((D-rhs).subs(e,0)))
print('T',sp.simplify(sp.diff(sp.diff(f,y).subs(y,1)*(1-e),e).subs(e,0)/(1-x)))
# 4. 表: C_l = -int h P'Q' dz
def C(l,xx):
    d=1-xx; qp=sp.lambdify(z,sp.diff(Q(l,z),z),'mpmath'); pp=sp.lambdify(z,sp.diff(sp.legendre(l,z),z),'mpmath')
    def g(zz):
        S=1+d*(zz-1)/2
        return -(-4*Hn(S,xx)/d**2)*pp(zz)*qp(zz)
    mp.mp.dps=260
    r=mp.quad(lambda w:g(1/w)/w**2,[mp.mpf('1e-14'),1e-6,1e-3,.01,.1,.3,.6,.9,1-mp.mpf('1e-20')]); mp.mp.dps=30; return r
Hn=lambda S,X:-2*(S-1)**3/(15*S**4)*((5-3*X)*S**2+(5-4*X)*S-3*X)
for xx in (mp.mpf(0),mp.mpf('.5'),mp.mpf('.9')):
    c=[C(l,xx) for l in (1,2,3,4)]
    print(xx,[mp.nstr(v,7) for v in c],mp.nstr(c[1]/c[0],6),
      'C1式',mp.nstr(mp.mpf(2)/5-mp.mpf(8)/15*mp.quad(lambda t:(1-t)**2/(1-xx*t),[0,1]),7))
