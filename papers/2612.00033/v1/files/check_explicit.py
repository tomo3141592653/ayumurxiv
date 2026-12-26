"""Constants of Proposition 8 (explicit error at y=1), c0=12, and the exact formula for V(1).
V_c(1) = zeta(c)^-1 sum_N c(N) N^(-c/2),  c(N) = eps_N r2(N) sum_{1<=a<=sqrt(N)/2} r2(N-4a^2)."""
from mpmath import mp, mpf, zeta, dirichlet, pi, sqrt
import math
from collections import Counter
mp.dps=30
M=4000; r2=[0]*(M+1); R=math.isqrt(M)
for x in range(-R,R+1):
    for y in range(-R,R+1):
        if x*x+y*y<=M: r2[x*x+y*y]+=1
cN=[0]*(M+1)
for N in range(4,M+1):
    s=r2[N]*sum(r2[N-4*a*a] for a in range(1,math.isqrt(N)//2+1)); cN[N]=s if N%2==0 else s//2; assert N%2==0 or s%2==0
print("c(N), N=4..16:",cN[4:17])
# independent count of (6) without gcd condition
K=16; cnt=Counter(); r=range(-4,5)
for A in r:
    for B in r:
        for a in range(1,3):
            for p in r:
                for q in r:
                    if A*B-p*q==-a*a:
                        h=A*A+B*B+2*a*a+p*p+q*q
                        if h<=K: cnt[h]+=1
assert all(cnt[N]==cN[N] for N in range(4,K+1)); print("direct count agrees up to N=16")
V=lambda c:sum(mpf(cN[N])*mpf(N)**(-mpf(c)/2) for N in range(4,M+1))/zeta(c)
mu=lambda c:2*zeta(mpf(c)/2)*dirichlet(mpf(c)/2,[0,1,0,-1])/zeta(c)
for c in (7,9,11,20,40): print("c",c,"mu",mp.nstr(mu(c),8),"2^cV/(2mu^2)",mp.nstr(2**c*V(c)/2/mu(c)**2,6))
tailV=mpf(64)/7*mpf(M)**(-3.5)   # c(N)<=32 N^{3/2}
A1=5**6*(mu(12)-2-2*mpf(2)**-6); A2=mpf(8)**6*(V(12)+tailV-4*mpf(2)**-12-16*mpf(5)**-6)
Z=16*(1-mpf(2)**-5+mpf(2)**-8)*zeta(6)*zeta(3); k12=mpf(2)**12/384*(Z-16)**4
z8=Counter(); # check of the eight-square sum: sum_{|v|^2=n} from convolution
th=[r2[n] for n in range(0,601)]
conv=lambda a,b:[sum(a[i]*b[n-i] for i in range(n+1)) for n in range(601)]
r4=conv(th,th); r8=conv(r4,r4); print("Z direct (n<=600)",mp.nstr(sum(mpf(r8[n])*mpf(n)**-6 for n in range(1,601)),8),"formula",mp.nstr(Z,8))
K4=k12*4**12; print("mean const",mp.nstr(A1,7),"var const",mp.nstr(A2,7),"kappa4(12)<=",mp.nstr(k12,7),"K4",mp.nstr(K4,6))
def bound(c):
    v=1+4*mpf('.8')**(mpf(c)/2)+mpf(26)/4*mpf(2)**(-mpf(c)/2); K=mpf('1.52e10')
    # e1 is 2^(c/2) 2^c times the bound (8) with V equal to 4v 2^(-c)
    e1=(sqrt(3)*(4*v)**1.5+sqrt(4*v*K))/3
    d=mpf(2)**(-mpf(c)/2)+mpf('2.05')*mpf(5)**(-mpf(c)/2)
    e2=max(mpf(26)/8, 2*d*mpf(2)**(mpf(c)/2)*(mpf(1)/2+2*mpf('.8')**(mpf(c)/2)))
    return e1+e2
print("2^{c/2} x error bound: c=12",mp.nstr(bound(12),8),"c=13",mp.nstr(bound(13),8),"c=60",mp.nstr(bound(60),8))
for c in (40,50,60): print(c,mp.nstr(2*mpf('.8')**(c/2),4),mp.nstr(mpf('1.21e5')*mpf(2)**(-c/2),4))
