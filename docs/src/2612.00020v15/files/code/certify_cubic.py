"""Ball-arithmetic proof (python-flint) for the cubic correction:
 (A) C_1..C_5 = sum of 5 positive multiples of Phi(u_i): inside the cone K'_5;
 (B) y with y.Phi = 0 at u=1 and double zeros at two rational points; by the zero count (<=5 with multiplicity)
     y.Phi has one sign on [1,oo), and y.C has the other sign: C_1..C_6 outside K'_6.
run: uv run --no-project --with python-flint python certify_cubic.py"""
from flint import arb, acb, arb_mat, fmpq, fmpq_poly, ctx
ctx.prec=600
def legd(l):                       # coefficients in t=b^2 of P_l'(1-2t)
    x=fmpq_poly([0,1]); p,q=fmpq_poly([1]),x
    for n in range(1,l): p,q=q,((2*n+1)*x*q-n*p)*fmpq(1,n+1)
    return [c for c in q.derivative()(fmpq_poly([1,-2])).coeffs()]
PC=[legd(l) for l in range(1,7)]
def phi(u,F,an=False):                      # Phi_l(u)=int_0^1 P_l'(1-2b^2)(u-sqrt(u^2-1+b^2)) db
    c2=u*u-1; L=(((u+1)/(u-1)).log(analytic=an) if F is acb else ((u+1)/(u-1)).log())/2
    J=[(u+c2*L)/2]
    for k in range(1,6): J.append((u**3-(2*k-1)*c2*J[-1])/(2*k+2))
    return [sum((F(c)*(u/(2*k+1)-J[k]) for k,c in enumerate(p)),F(0)) for p in PC]
def dphi(u,F):
    c2=u*u-1; I=[((u+1)/(u-1)).log()/2]
    for k in range(1,6): I.append((u-(2*k-1)*c2*I[-1])/(2*k))
    return [sum((F(c)*(F(1)/(2*k+1)-u*I[k]) for k,c in enumerate(p)),F(0)) for p in PC]
one=[arb(l)/2 for l in range(1,7)] # Phi_l(1)
inf=[arb(fmpq(3*l*(l+1),2*(2*l+1))) for l in range(1,7)]  # direction at u=oo
# data C_l=int h'' Phi_l du, h''=24(9s-13)/s^7 (lambda_3=1), s=(1+1/v)/2, u=1/v, v in (0,1).
# omitted: v<e0: |P_l'|<=21, 0<Phi_1<=v, |h''|<=24*9*2^6 v^6 -> < 3e5 v^5 ; v>1-e1: integrand < 24*4*21*4 < 1e4
e0,e1=fmpq(1,10**6),fmpq(1,10**40)
def integrand(l):
    def f(v,an):
        s=(1+1/v)/2
        return 24*(9*s-13)/s**7*phi(1/v,acb,an)[l]/v**2
    return f
C=[]
for l in range(6):
    val=acb(0); pts=[e0,fmpq(1,100),fmpq(1,4),fmpq(3,4),fmpq(99,100),1-fmpq(1,10**6),1-fmpq(1,10**15),1-e1]
    for a,b in zip(pts,pts[1:]): val+=acb.integral(integrand(l),acb(a),acb(b),abs_tol=arb(10)**-45,rel_tol=arb(10)**-45)
    C.append(val.real+arb(0,1e-29)); print('C',l+1,C[-1].str(25))
C=[-c for c in C]   # the cone is used with the overall sign that makes C_1>0
def solve(cols,rhs): 
    n=len(rhs); return arb_mat([[cols[j][i] for j in range(n)] for i in range(n)]).solve(arb_mat([[r] for r in rhs]))
# (B)
u1,u2=arb(fmpq(10267,10000)),arb(fmpq(11898,10000))
rows=[one,phi(u1,arb),dphi(u1,arb),phi(u2,arb),dphi(u2,arb)]
A=arb_mat([[r[i] for i in range(5)] for r in rows]); y=A.solve(arb_mat([[-r[5]] for r in rows]))
y=[y[i,0] for i in range(5)]+[arb(1)]
at=lambda v:sum(a*b for a,b in zip(y,v))
print('y',[t.str(8) for t in y]); print('y.Phi at oo',at(inf).str(10),' at u=2',at(phi(arb(2),arb)).str(10),' y.C',at(C).str(10))
s1,s2=at(phi(arb(2),arb)),at(C)
print('OUTSIDE for N=6 proved:', bool((s1>0 and s2<0) or (s1<0 and s2>0)))
# (A) five nodes found by linear programming on a coarse float grid
if __name__=='__main__':
    import itertools
    cand=[fmpq(k,100) for k in (102,104,108,115,125,150,200,300,500,1000,3000)]
    V=[one]+[phi(arb(c),arb) for c in cand]; names=[fmpq(1)]+cand
    for idx in itertools.combinations(range(len(V)),5):
        try: w=solve([V[i][:5] for i in idx],C[:5])
        except ZeroDivisionError: continue
        if all(w[i,0]>0 for i in range(5)):
            print('INSIDE for N=5 proved: nodes',[str(names[i]) for i in idx],'weights',[w[i,0].str(8) for i in range(5)]); break
    else: print('no representation on this list')
