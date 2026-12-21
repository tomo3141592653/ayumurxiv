# b-1 が素数冪のときの創始頂点数 F_b。子は σ_b(mx)=x を満たす x≥2 を全部数える（x は M/gcd(m-1,M) の倍数、x ≤ M(d(m)+d(x))）
import sys
from math import gcd
def digsum(n,b):
    s=0
    while n: n,r=divmod(n,b); s+=r
    return s
def ndig(n,b):
    d=0
    while n: n//=b; d+=1
    return d
def children(m,b):
    M=b-1; st=M//gcd(m-1,M); x=st; out=[]
    while True:
        if x>M*(ndig(m,b)+ndig(x,b)): break
        if x>=2 and digsum(m*x,b)==x: out.append(m*x)
        x+=st
    return out
def F(b,maxlev=10**9):
    M=b-1; lev=[1]; f=0; depth=0
    while lev and depth<maxlev:
        nxt=[]
        for m in lev:
            for y in children(m,b):
                if y%M==0: f+=1      # 創始頂点（親は類0でない）
                else: nxt.append(y)
        lev=nxt; depth+=1
    return f,depth
if __name__=='__main__':
    for b in map(int,sys.argv[1:]):
        f,d=F(b); M=b-1
        # 素因数分解
        p=next(q for q in range(2,M+1) if M%q==0); e=0; t=M
        while t%p==0: t//=p; e+=1
        pp = t==1
        print(f'b={b} M={M} {"p^e="+str(p)+"^"+str(e) if pp else "素数冪でない"} F={f} 非零類が尽きた層={d}' + (f'  F/(e M (1-1/p))={f/(e*M*(1-1/p)):.3f}' if pp else ''))
