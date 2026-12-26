"""独立な検算3: r=0 の P の (0,1) の根の個数を Sturm 列（自前、整数の原始擬剰余列）で数え、二分で挟む。Descartes・因数分解は使わない。
強結合の先頭項の予言、値 z=3/5、R の根の位置も見る。"""
import sys
sys.path.insert(0,'../files')
import horizontal, cert
from flint import fmpz_poly, fmpq
from fractions import Fraction as Fr
from math import log
import numpy as np
def prim(p):
    c=int(p.content()); return fmpz_poly([int(t)//c for t in p.coeffs()])
def sturm(p):
    s=[prim(p),prim(p.derivative())]
    while s[-1].degree()>0:
        a,b=s[-2],s[-1]; k=a.degree()-b.degree()+1; l=int(b[b.degree()]); k+=k%2       # l^k>0
        r=divmod(a*fmpz_poly([l**k]),b)[1]
        if r==0: break
        s.append(prim(-r))
    return s
def sg(p,x):
    n,d=x.numerator,x.denominator; v=0; q=1
    for c in reversed([int(t) for t in p.coeffs()]): v=v*n+c*q; q*=d
    return (v>0)-(v<0)
def var(s,x):
    v=[t for t in (sg(p,x) for p in s) if t]; return sum(a!=b for a,b in zip(v,v[1:]))
def roots(P):
    a,b,R=cert.strip(P); g=R.gcd(R.derivative()); sq=divmod(R,g)[0] if g.degree()>0 else R
    s=sturm(sq); st=[(Fr(0),Fr(1))]; out=[]
    while st:
        l,r=st.pop(); k=var(s,l)-var(s,r)
        if k==0: continue
        if k==1 and r-l<Fr(1,10**6):
            sl=sg(sq,l)
            while r-l>Fr(1,10**17):
                m=(l+r)/2
                if sg(sq,m)==sl: l=m
                else: r=m
            mult='偶' if sg(R,l-Fr(1,10**9))==sg(R,r+Fr(1,10**9)) else '奇'
            out.append((mult,round(-2*log(l),12))); continue
        m=(l+r)/2
        while sg(sq,m)==0: m=(l+m)/2
        st+=[(l,m),(m,r)]
    return sorted(out,key=lambda t:t[1]),R
def go(Lx,Ly,D,i,j,S):
    Z,_=horizontal.allZ(Lx,Ly,D,'0'); P=Z[S|1<<i|1<<j]*Z[S]-Z[S|1<<i]*Z[S|1<<j]
    o,R=roots(P); print((Lx,Ly,D),(i,j,bin(S)),'deg',R.degree(),'根(重複度の偶奇,beta)',o,'符号 z=.999,.5,.05',[sg(P,Fr(*q)) for q in ((999,1000),(1,2),(1,20))],flush=True)
if __name__=='__main__':
    if len(sys.argv)<2: go(3,1,1,0,2,2); go(4,1,1,0,3,4); go(3,2,1,0,5,0b011100)   # 4x1 2層は別に sign2.py で符号だけ
    Z,_=horizontal.allZ(4,1,1,'0'); A,B=0b0101,0b1100
    def ev(p,x):
        v=Fr(0)
        for c in reversed([int(t) for t in p.coeffs()]): v=v*x+c
        return v
    ra=lambda x:ev(Z[A|B],x)*ev(Z[A&B],x)/(ev(Z[A],x)*ev(Z[B],x))-1
    for k in (3,5,7): print('eps=1e-%d D/eps^6='%k,float(ra(1-Fr(1,10**k))*10**(6*k)))
    ph=lambda m:(Fr(3,2)*Fr(2,3)**m+Fr(5,3))/(Fr(2,3)**m+2)
    print('予言',float(2*ph(5)*(ph(8)-ph(5))),' z=3/5:',float(ra(Fr(3,5))))
    # 1円定理: R の根が |y-1/2|<=1/2 に無ければ係数は全部正
    for a in ((2,1,1),(3,1,1),(2,2,1)):
        Z,_=horizontal.allZ(*a); n=a[0]*a[1]; w=[]
        for i in range(n):
            for j in range(i+1,n):
                for S in range(2**n):
                    if S>>i&1 or S>>j&1: continue
                    R=cert.strip(Z[S|1<<i|1<<j]*Z[S]-Z[S|1<<i]*Z[S|1<<j])[2]
                    rt=[complex(float(c.real),float(c.imag)) for c,_ in R.complex_roots()]
                    w.append(min(abs(t-.5) for t in rt))
        print(a,'R の根の min|y-1/2| =',min(w),'円板の中に根を持つ組',sum(t<.5 for t in w),'/',len(w),flush=True)
