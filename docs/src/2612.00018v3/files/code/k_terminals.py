"""§9 の Y_k（k 端子、内側の頂点 k 個）: 対称な置き方の長さ E(r) を最小化する。k=3,4 は sympy で厳密に、k=5,6 は小数で。"""
import sympy as sp
from scipy.optimize import minimize_scalar
r=sp.symbols('r',real=True)
for k in (3,4,5,6):
    R=sp.sqrt(sp.Rational(k-1,2*k)); E=k*(k-1)*sp.sqrt(R**2+r**2-2*R*r/(k-1))+k/(2*R)*r; T=(k-1)**2
    star=sp.sqrt(sp.Rational(2*(k-1),k))
    if k<=4:
        s=[x for x in sp.solve(sp.diff(E,r),r) if x.is_real][0]; v=sp.simplify(E.subs(r,s))
        print(f'k={k} r={sp.nsimplify(s)} E={v} T/E={sp.nsimplify(sp.simplify(T/v))}={float(T/v):.9f} 星 {float(star):.9f}')
    else:
        f=sp.lambdify(r,E); m=minimize_scalar(f,bounds=(0,0.5),method='bounded',options={'xatol':1e-12})
        print(f'k={k} r={m.x:.9f} E={m.fun:.9f} T/E={T/m.fun:.9f}（小数） 星 {float(star):.9f}')

# §9 の W_3^{(4)}（k=4, n=3）: T=18 を全探索で、E を有理数の置き方の長さ（平方根は切り上げ）で上から
import itertools
from fractions import Fraction as Fr
from math import isqrt, comb
k=4; n=3
V=[a for a in itertools.product(range(n),repeat=k) if sum(a)==n-1]
Ein=[(u,v) for u in range(len(V)) for v in range(u+1,len(V)) if sum(abs(x-y) for x,y in zip(V[u],V[v]))==2]
Et=[(u,a) for u in range(len(V)) for a in range(k) if V[u][a]==0]
best=min(sum(Fr(1,k-1) for u,v in Ein if L[u]!=L[v])+sum(1 for u,a in Et if L[u]!=a) for L in itertools.product(range(k),repeat=len(V)))
print('W_3^(4): T =',best,' 公式', (k-1)*comb(n+k-3,k-2))
gram=lambda i,j: Fr(k-1,2*k) if i==j else Fr(-1,2*k)          # a_i·a_j（辺1の正単体）
def norm2(c): return sum(c[i]*c[j]*gram(i,j) for i in range(k) for j in range(k))
def pos(a):   # 置き方: 2e_i は −0.103 a_i、e_i+e_j は −0.063 (a_i+a_j)。係数のベクトルで表す
    if 2 in a: c=[Fr(0)]*k; c[a.index(2)]=Fr(-103,1000); return c
    c=[Fr(-63,1000) if a[i]==1 else Fr(0) for i in range(k)]; return c
S=10**12
def sqrt_up(q): v=q*S*S; t=-(-v.numerator//v.denominator); r=isqrt(t); return Fr(r if r*r>=t else r+1,S)
E=Fr(0)
for u,v in Ein: E+=Fr(1,k-1)*sqrt_up(norm2([x-y for x,y in zip(pos(V[u]),pos(V[v]))]))
for u,a in Et: c=pos(V[u]); c=[x-(1 if i==a else 0) for i,x in enumerate(c)]; E+=sqrt_up(norm2(c))
r=Fr(best)/E
print('W_3^(4): E ≤',float(E),' T/E ≥',(r.numerator*10**9//r.denominator)/1e9,'（切り下げ）')
