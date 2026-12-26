"""全温度の式: V(y) ~ 2(2y)^-c S_c(2y) + 2(1+y^2)^-c,  S_c(t)=sum_{B in Z}(1+B^2/t^2)^(-c/2)
左辺は AB-rs=-a^2, gcd=1, a>0 の整数解を H_y^2=A^2y^4+(2a^2+r^2+s^2)y^2+B^2 で直接足す（rank C=1 も 2 も同じ列挙）。
打ち切り: H_y^2 <= R*4y^2。"""
import math
from math import gcd
def V(c,y,R):
    lim=R*4*y*y; v1=v2=0.0; Bm=math.isqrt(int(lim)); Am=int(math.sqrt(lim)/y**2)
    M=lim/y**2   # 2a^2+r^2+s^2 <= M
    for A in range(-Am,Am+1):
        rem=lim-A*A*y**4
        for a in range(1,int(math.sqrt(M/2))+1):
            if 2*a*a*y*y>rem: break
            if A==0:   # rs=a^2, B は自由
                for r in range(1,a*a+1):
                    if a*a%r: continue
                    s=a*a//r
                    if r*r+s*s+2*a*a>M: continue
                    g=gcd(gcd(a,r),s); h=(2*a*a+r*r+s*s)*y*y
                    for B in range(-Bm,Bm+1):
                        if gcd(g,B)==1 and h+B*B<=lim: v1+=2*(h+B*B)**(-c/2)   # (r,s),(-r,-s)
            else:
                rm=int(math.sqrt(M))
                for r in range(-rm,rm+1):
                    if (2*a*a+r*r)*y*y+A*A*y**4>lim: continue
                    for s in range(-rm,rm+1):
                        k=r*s-a*a
                        if k%A: continue
                        B=k//A; h=A*A*y**4+(2*a*a+r*r+s*s)*y*y+B*B
                        if h<=lim and gcd(gcd(gcd(A,B),gcd(a,r)),s)==1: v2+=h**(-c/2)
    return v1,v2
def S(c,t): return 1+2*sum((1+B*B/t/t)**(-c/2) for B in range(1,int(60*t)+60))
for c in (12,24,48):
    for y in (1,1.3,2,4,8,16):
        R={12:12,24:6,48:4}[c]
        v1,v2=V(c,y,R); lead=2*(2*y)**(-c)*S(c,2*y)+2*(1+y*y)**(-c)
        print(f"c={c} y={y} y/sqrt(c)={y/c**.5:.2f} S={S(c,2*y):.3f} V/formula={(v1+v2)/lead:.5f}  V/(old leading)={(v1+v2)/(2*(2*y)**(-c)+2*(1+y*y)**(-c)):.4f}")
