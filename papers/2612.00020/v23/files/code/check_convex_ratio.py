"""H'' が一定符号なら C_l/C_1 < l (l>=2)。
核: int_1^oo (z-1)K(z,a)dz = (1-a)^(-3/2)/8、int_0^1 (1-P_l(2a-1))(1-a)^(-3/2)da = 4l
=> int_1^oo (z-1)M_l dz = l/2。h''>=0 は折れ線 (z-u)_+ の重ね合わせなので J_l(u)=int_u^oo (z-u)M_l dz の比を見る。"""
import mpmath as mp, sympy as sp
mp.mp.dps=20
z,a=sp.symbols('z a',positive=True)
# 原始関数の候補 F=(A z^3+B z^2+C z+E)/(z^2-a)^{3/2} を解く
A,B,C,E=sp.symbols('A B C E')
F=(A*z**3+B*z**2+C*z+E)/(z**2-a)**sp.Rational(3,2)
num=sp.expand(sp.simplify((sp.diff(F,z)*(z**2-a)**sp.Rational(5,2))-(z-1)*((2-a)*z**2-a*(2*a-1))))
sol=sp.solve(sp.Poly(num,z).coeffs(),[A,B,C,E],dict=True); print('primitive',sol)
F=F.subs(sol[0]); val=sp.simplify((sp.limit(F.subs(a,sp.Rational(1,3)),z,sp.oo)-F.subs({z:1,a:sp.Rational(1,3)}))); print('a=1/3 で int =',val, ' 一般:',sp.simplify(F.subs(z,1)))
for l in range(1,9):
    v=sp.integrate(sp.expand(sp.cancel((1-sp.legendre(l,1-2*a**2))/a**2))*2,(a,0,1)); assert v==4*l   # 1-a -> a^2
print('int(1-P_l)(1-a)^(-3/2)=4l: l=1..8 ok')
def Q(l,x):  # 減る Legendre（級数、x>1）
    return mp.sqrt(mp.pi)*mp.gamma(l+1)/mp.gamma(l+mp.mpf(3)/2)/(2*x)**(l+1)*mp.hyp2f1((l+1)/mp.mpf(2),(l+2)/mp.mpf(2),l+mp.mpf(3)/2,1/x**2)
def M(l,x):
    p=x*x-1; dP=l*(x*mp.legendre(l,x)-mp.legendre(l-1,x))/p; dQ=l*(x*Q(l,x)-(Q(l-1,x) if l>1 else mp.log((x+1)/(x-1))/2))/p
    return -dP*dQ
def J(l,u): return mp.quad(lambda x:(x-u)*M(l,x),[u,u+.1,u+1,u+5,u+40,mp.inf])
for l in (1,2,3,4): print('J_%d(1) - l/2 ='%l, mp.nstr(J(l,mp.mpf(1))-mp.mpf(l)/2,3))
for u in ('1.001','1.1','2','10','100'):
    u=mp.mpf(u); j=J(1,u); print('u=',u,[mp.nstr(J(l,u)/j,7) for l in (2,3,4)])
print('下限',[mp.nstr(mp.mpf(3*l*(l+1))/(2*(2*l+1)),7) for l in (2,3,4)])
