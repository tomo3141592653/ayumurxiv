"""Checks for Appendix A.7 (sign of A_K on 1 < Delta < 2) and for the superspace check of Lemma 2.

(1) The bound 5/3 (15/4 - pi^2/3) < 11/6, the closed form of the m = 0, 1 terms, and the full sums.
(2) With sigma = antisymmetric part of theta adj(y) theta^T: sigma^2/det y = -2 theta_1 theta_2 theta_3 theta_4, sigma^3 = 0,
    and x det y - sigma is invariant under theta -> theta + eta y with the induced shift of x.
"""
import mpmath as mp, itertools, sympy as sp
mp.mp.dps=25
# (1) A_K<0: bound pieces
print("5/3*(15/4-pi^2/3) =", mp.mpf(5)/3*(mp.mpf(15)/4-mp.pi**2/3), " vs 11/6")
K=lambda z:(1-z)*(1+z**3)/z**2+2*mp.log(z)
print("int K z^2/(1-z) =", mp.quad(lambda z:K(z)*z*z/(1-z),[0,.01,.5,.99,1]), mp.mpf(15)/4-mp.pi**2/3)
def M(s): return 1/(s-1)-1/s+1/(s+2)-1/(s+3)-2/(s+1)**2
for D in map(mp.mpf,("1.0001","1.3","1.7","1.99")):
    c=[mp.mpf(1)]
    for m in range(3000): c.append(c[-1]*(D+1+m)*(D+2+m)/((2*D+4+m)*(m+1)))
    head=c[0]*M(D-1)+c[1]*M(D); tail=sum(c[m]*M(D-1+m) for m in range(2,3000))
    neg=1/(D-2)-1/(2*D)-2/D**2+1/((D+1)*(D+2))+(D+1)/(2*(D+2)*(D+3))-1/(D+1)
    print("D",mp.nstr(D,6),"head",mp.nstr(head,10),"formula",mp.nstr(neg,10),"tail",mp.nstr(tail,8),"sum",mp.nstr(head+tail,10))
# asymptotics of q = q_R-2q_L
q=lambda w:1/w**2-1/w-1/(1-w)**2+1/(1-w)-2*mp.log((w-1)/w)
print("w^3 q at 1e4:", q(mp.mpf(10)**4)*mp.mpf(10)**12)
# (2) H3: Grassmann algebra. theta_{a,al}, a,al=1,2 -> 4 generators
x,p,e=sp.symbols('x p e'); y11,y12,y22=sp.symbols('y11 y12 y22')
class G:
    def __init__(s,d): s.d={k:sp.expand(v) for k,v in d.items() if sp.expand(v)!=0}
    def __add__(s,o):
        d=dict(s.d)
        for k,v in o.d.items(): d[k]=d.get(k,0)+v
        return G(d)
    def __mul__(s,o):
        if not isinstance(o,G): return G({k:v*o for k,v in s.d.items()})
        d={}
        for k,v in s.d.items():
            for l,u in o.d.items():
                if set(k)&set(l): continue
                m=list(k+l); sg=1
                for i in range(len(m)):
                    for j in range(i): sg*= -1 if m[j]>m[i] else 1
                t=tuple(sorted(m)); d[t]=d.get(t,0)+sg*v*u
        return G(d)
N=lambda c:G({():c})
# generators 0..3 = theta_{a al} (index 2a+al); 4..7 = eta_{a al} (parameters)
th=[[G({(2*a+al,):1}) for al in range(2)] for a in range(2)]
et=[[G({(4+2*a+al,):1}) for al in range(2)] for a in range(2)]
Y=sp.Matrix([[y11,y12],[y12,y22]]); dety=Y.det()
adj=Y.adjugate()   # det y * y^{-1}
def quad(A,B):   # (A adj B^T)_{12}: antisymmetric 2x2 matrix, single component
    r=G({})
    for i in range(2):
        for j in range(2): r=r+(A[0][i]*B[1][j])*adj[i,j]
    return r
S=quad(th,th)
sym=G({})
for i in range(2):
    for j in range(2): sym=sym+(th[0][i]*th[0][j])*adj[i,j]
print("diagonal of theta adj(y) theta^T vanishes:", sym.d=={})
S2=S*S
print("S^2/det y:", {k:sp.factor(v/dety) for k,v in S2.d.items()}, " S^3=0:", (S2*S).d=={})
# F = det y (x - S/det y)^p  => theta^4 term = p(p-1)/2 x^(p-2) S^2/det y : polynomial in y, y-independent
# invariance under X -> g X g^st, g=[[1,eta],[0,1]]:  theta-> theta+eta y,  x eps -> x eps + (eta theta^T - theta eta^T)_{antisym} + eta y eta^T
def add(A,B): return [[A[i][j]+B[i][j] for j in range(2)] for i in range(2)]
ey=[[G({}) for _ in range(2)] for _ in range(2)]
for a in range(2):
    for al in range(2):
        for b in range(2): ey[a][al]=ey[a][al]+et[a][b]*Y[b,al]
th2=add(th,ey)
Snew=quad(th2,th2)
def dot(A,B):
    r=G({})
    for i in range(2): r=r+A[0][i]*B[1][i]
    return r
# x' : top-right block of g X g^T with B-block theta and lower-left theta^T (sign s fixed by antisymmetry)
def yq(A,B):
    r=G({})
    for i in range(2):
        for j in range(2): r=r+(A[0][i]*B[1][j])*Y[i,j]
    return r
dx=dot(et,th)+dot(th,et)+yq(et,et)
diff=Snew+S*(-1)+dx*(-dety)
print("Schur combination x*det y - S invariant (x shifts by dx):", diff.d=={})
