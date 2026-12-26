"""独立な検算2: (c) の規格化、端の指数 a,b の式、Theorem 2 の根（sympy の Sturm 列）、円板の中の根"""
import sys, itertools
sys.path.insert(0,'../files')
import crosscheck, vertical, horizontal, cert
from fractions import Fraction as Fr
import sympy as sp
print('--- (c)=(b)?')
for Lx,Ly in ((2,1),(3,1),(2,2)):
    c=crosscheck.flux_sum(Lx,Ly); b,_=vertical.allZ(Lx,Ly,1); n=Lx*Ly
    print(Lx,Ly,'identical',all(c[A]==b[A] for A in b),' b=6^(2n)c',all(c[A]*36**n==b[A] for A in b),flush=True)
def dist(i,j,Ly): return abs(i//Ly-j//Ly)+abs(i%Ly-j%Ly)
def adj(Lx,Ly): return {i:[j for j in range(Lx*Ly) if dist(i,j,Ly)==1] for i in range(Lx*Ly)}
def eform(i,j,A,Lx,Ly,ad):
    best=99
    for T in range(2**(Lx*Ly)):
        if not(T>>i&1 and T>>j&1): continue
        c=[k for k in range(Lx*Ly) if T>>k&1]; seen={i}; st=[i]
        while st:
            for k in ad[st.pop()]:
                if T>>k&1 and k not in seen: seen.add(k); st.append(k)
        if len(seen)<len(c): continue
        per=sum(4-sum(T>>k&1 for k in ad[q]) for q in c)
        best=min(best,per+2*sum(1 for q in c if not A>>q&1))
    return best
print('--- 端の指数')
for Lx,Ly,D in ((2,1,1),(3,1,1),(4,1,1),(5,1,1),(2,2,1),(3,1,2),(4,1,2),(3,2,1)):
    Z,_=horizontal.allZ(Lx,Ly,D); n=Lx*Ly; ad=adj(Lx,Ly); ok=True; N=set(); cnt=0;pos=True
    for i in range(n):
        for j in range(i+1,n):
            for S in range(2**n):
                if S>>i&1 or S>>j&1: continue
                P=Z[S|1<<i|1<<j]*Z[S]-Z[S|1<<i]*Z[S|1<<j]; a,b,R=cert.strip(P); dl=dist(i,j,Ly)
                pa=min(2*dl+2,dl+4); pb=6*bin(S).count('1')+6+eform(i,j,S|1<<i|1<<j,Lx,Ly,ad)
                ok&=(a==pa and b==pb); cnt+=1; pos&=R(0)>0 and R(1)>0
                N.add((dl,str(Fr(int(R(0)),int(Z[0](0))**2)) ))
    print(Lx,Ly,D,'a,b の式が全部一致',ok,cnt,'端の係数が正',pos,'(距離, R(0)/Z0(0)^2)',sorted(N),flush=True)
