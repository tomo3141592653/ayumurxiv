"""n=2 の原始ラグランジアンを Pluecker 座標 (A,B,a,p,q), AB-pq=a^2, gcd=1, ±同一視 で数える。
A=det C, B=det D, a=(e1,f1)小行列式=-(e2,f2), p,q=混合小行列式。H_y^2=A^2y^4+(2a^2+p^2+q^2)y^2+B^2。
1) 基底行列からの直接の列挙と個数が合うか 2) a=0 <=> 分解 3) V=sum_{a!=0}H^-c を c=7,9,11 で 4) 下界"""
import itertools, math
from math import gcd
from collections import Counter
N=14  # H_1^2 <= N^2
def quad(N):
    out=[]
    for A in range(-N,N+1):
        for B in range(-N,N+1):
            for a in range(0,N+1):
                if A*A+B*B+2*a*a>N*N: break
                k=A*B-a*a; rem=N*N-A*A-B*B-2*a*a
                if k==0:
                    r=math.isqrt(rem); pq=[(p,0) for p in range(-r,r+1)]+[(0,q) for q in range(-r,r+1) if q]
                else:
                    pq=[(s*d,k//(s*d)) for d in range(1,abs(k)+1) if k%d==0 for s in(1,-1)]
                for p,q in pq:
                    if p*p+q*q>rem: continue
                    if gcd(gcd(gcd(A,B),gcd(a,p)),q)!=1: continue
                    out.append((A,B,a,p,q,1.0 if a else 0.5)) # a>0 で±を固定。a=0 は半分の重み
    return out
Q=quad(N)
# 1) 直接: L=span(r1,r2), 係数 |.|<=3 の行から作る Pluecker ベクトルの集合（H^2<=8 までを比べる）
vs=[v for v in itertools.product(range(-3,4),repeat=4) if any(v)]
S={}
for r in vs:
    for s in vs:
        if r[0]*s[2]-r[2]*s[0]+r[1]*s[3]-r[3]*s[1]: continue   # 座標 (e1,e2,f1,f2)
        m=lambda i,j:r[i]*s[j]-r[j]*s[i]
        P=(m(0,1),m(2,3),m(0,2),m(1,3),m(0,3),m(1,2))
        h=P[0]**2+P[1]**2+sum(x*x for x in P[2:])
        if h==0 or h>8: continue
        g=0
        for x in P: g=gcd(g,x)
        if g!=1: continue
        nz=next(x for x in P if x); P=tuple(x*(1 if nz>0 else -1) for x in P); S[P]=h
dec=[P for P in S if P[2]==0]
print("direct  H^2:count (a!=0)",sorted(Counter(h for P,h in S.items() if P[2]).items()),"(a=0)",sorted(Counter(h for P,h in S.items() if P[2]==0).items()))
c1=Counter();c0=Counter()
for A,B,a,p,q,w in Q:
    h=A*A+B*B+2*a*a+p*p+q*q
    if h<=8: (c1 if a else c0)[h]+=w
print("quadric H^2:count (a!=0)",sorted(c1.items()),"(a=0)",sorted(c0.items()))
I=[t for t in Q if t[2]]
for y in (1,1.1,1.5,2,5):
    v=sorted(set(round((t[0]**2*y**4+(2*t[2]**2+t[3]**2+t[4]**2)*y*y+t[1]**2),9) for t in I))[:3]; print("y",y,"4y^2=",4*y*y,"(1+y^2)^2=",(1+y*y)**2,"4y^2+1=",4*y*y+1,"min H_y^2:",v)
for c in (7,9,11,20,40):
    V=sum((t[0]**2+t[1]**2+2*t[2]**2+t[3]**2+t[4]**2)**(-c/2) for t in I); m=sum((a*a+d*d)**(-c/2) for a in range(-200,201) for d in range(0,201) if gcd(a,d)==1 and (d>0 or a>0))
    print("c",c,"V/Vlead",round(V/(4*2**-c),4),"m",round(m,5),"2^c V/(2m^2)",round(2**c*V/2/m/m,4))
