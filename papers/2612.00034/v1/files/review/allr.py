"""残った課題を解く: 面の結合 r を連続変数にした証明。
Z(A)=sum_F zf^{sum e(F_x)} (-1)^{F(A)} Vhat(F)^2、Vhat は z だけの整数係数多項式。z=y^b, zf=y*t とすると
0<t<=1 が r>=1/b の全部（z=y^b, zf=z^r=y^{rb}<=y）。P(y,t) を t=1/(1+v) で v の多項式にし、v の各係数（y の多項式）が
Lemma 3 の判定で >=0 なら、r>=1/b の全部と beta>0 の全部で P>0。
usage: allr.py Lx Ly D b"""
import sys, itertools
from math import comb
sys.path.insert(0,'../files')
import numpy as np
from flint import fmpz_poly
import vertical, cert
from cert import E6, hpoly, sign_by_coefficients
def table(Lx,Ly):
    """D=1: M[eps][k]=sum over F of parity eps, sum e(F)=k of (Vhat/6^n)^2 as polynomial in z"""
    n=Lx*Ly; h=vertical.oarr(hpoly(1)); S=np.indices((6,)*n); one=fmpz_poly([1]); L=vertical.oarr([one]*6**n,(6,)*n)
    c=lambda x,y:x*Ly+y
    for x in range(Lx):
        for y in range(Ly):
            for _ in range(1+(x==0)+(x==Lx-1)+(y==0)+(y==Ly-1)): L=L*h[S[c(x,y)]]
            if x+1<Lx: L=L*h[(S[c(x,y)]-S[c(x+1,y)])%6]
            if y+1<Ly: L=L*h[(S[c(x,y)]-S[c(x,y+1)])%6]
    a,b=vertical.dft(L.copy(),vertical.oarr([fmpz_poly([0])]*6**n,(6,)*n),n,1)
    M=[[fmpz_poly([0])]*(4*n+1) for _ in range(2**n)]
    for F in itertools.product(range(6),repeat=n):
        assert b[F]==0; q,r=divmod(a[F],fmpz_poly([6**n])); assert r==0
        M[sum((f&1)<<i for i,f in enumerate(F))][sum(E6[f] for f in F)]+=q*q
    return M
if __name__=='__main__':
    Lx,Ly,D,b=map(int,sys.argv[1:5]); assert D==1; n=Lx*Ly; M=table(Lx,Ly); K=4*n
    Z=[[sum((M[e][k]*(-1)**bin(e&A).count('1') for e in range(2**n)),fmpz_poly([0])) for k in range(K+1)] for A in range(2**n)]
    chk=vertical.allZ(Lx,Ly,1,'1/2')[0]     # 照合 r=1/2: z=y^2, zf=y
    sub=lambda p,b:fmpz_poly([int(p[i//b]) if i%b==0 else 0 for i in range(p.degree()*b+1)]) if p!=0 else p
    assert all(sum((sub(Z[A][k],2)*cert.mono(k) for k in range(K+1)),fmpz_poly([0]))*36**n==chk[A] for A in range(2**n)); print('r=1/2 で files/ と一致')
    def mul(p,q):
        o=[fmpz_poly([0])]*(2*K+1)
        for i,s in enumerate(p):
            if s!=0:
                for j,t in enumerate(q):
                    if t!=0: o[i+j]=o[i+j]+s*t
        return o
    def test(co):
        """co[k](z) zf^k; returns True if all v-coefficients certified >=0 and not all zero"""
        while co and co[-1]==0: co=co[:-1]
        lo=next(k for k,c in enumerate(co) if c!=0); co=[sub(c,b)*cert.mono(k) for k,c in enumerate(co)][lo:]; d=len(co)-1
        r=[sign_by_coefficients(sum((co[k]*comb(d-k,m) for k in range(d-m+1)),fmpz_poly([0]))) for m in range(d+1)]
        return all(x in (0,1) for x in r) and 1 in r
    print('Z(S)>0:',all(test(Z[A]) for A in range(2**n)))
    bad=[];N=0
    for i in range(n):
        for j in range(i+1,n):
            for S in range(2**n):
                if S>>i&1 or S>>j&1: continue
                p=mul(Z[S|1<<i|1<<j],Z[S]); q=mul(Z[S|1<<i],Z[S|1<<j]); N+=1
                if not test([s-t for s,t in zip(p,q)]): bad.append((i,j,bin(S)))
    print(f'{Lx}x{Ly} 1層: r>=1/{b} の全部で証明できた組 {N-len(bad)}/{N}',bad[:8],flush=True)
