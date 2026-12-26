"""継ぎ目の判定。帯の左半分が列の模様 m1、右半分が m2（間に j 列までの任意の模様 Mid）で、どちらも長いとき
Z(a,b) ≈ Σ_{n,m∈{0,1}} L_n(a) μ_n^{d1} X_{mn} μ'_m^{d2} R_m(b)、X_{mn}=⟨ψ'_m, s2 T Mid s1 ψ_n⟩。
2×2 の行列式の積の公式で  Z11 Z00 − Z10 Z01 ∝ Δρ_L(a)·Δρ_R(b)·det X。
ψ_1, ψ'_1 の符号を「端に1マス足すと ρ_1 が増える」向きにそろえたとき det X<0 なら、十分長い帯で D<0。
使い方: asym2.py N q Ly j r β1,β2,...  全部の (m1,Mid,m2) を調べ、β ごとに正規化した det の最小を出す"""
import sys,itertools,numpy as np
from scipy.sparse.linalg import LinearOperator,eigsh
from col import hat
from asym import setup
def bulk(col,end,T,P,m,Ly,k=2):
    s=np.sqrt(col[m]);n=len(s);op=LinearOperator((n,n),matvec=lambda v:P(s*T(s*P(v.ravel()))),dtype=float)
    lam,psi=eigsh(op,k=4,which='LA',tol=1e-14);o=np.argsort(-lam);lam=lam[o];psi=psi[:,o]
    if psi[:,0].sum()<0:psi[:,0]*=-1
    rho={}
    def rec(x,v,mask):
        if x==k:
            p=(s*T(v))@psi[:,:2];rho[mask]=p[1]/p[0];return
        for g in range(2**Ly):rec(x+1,(end if x==0 else T(v))*col[g],mask|g<<(x*Ly))
    rec(0,None,0)
    inc=[rho[g|1<<b]-rho[g] for g in rho for b in range(k*Ly) if not g>>b&1];lo,hi=min(inc),max(inc)
    mixed=lo*hi<0 and min(-lo,hi)>1e-7*max(-lo,hi)
    if hi<-lo:psi[:,1]*=-1
    return lam,psi[:,:2],s,mixed
def scan(N,q,Ly,j,h,c):
    col,end,T,P=setup(N,q,Ly,h,c);B={m:bulk(col,end,T,P,m,Ly) for m in range(2**Ly)};out=[]
    for m1 in B:
        lam1,p1,s1,mx1=B[m1];V=[(s1*p1[:,0],s1*p1[:,1])]
        mids=[()]
        for jj in range(1,j+1):mids+=list(itertools.product(range(2**Ly),repeat=jj))
        for mid in mids:
            a=[s1*p1[:,0],s1*p1[:,1]]
            for g in mid:a=[col[g]*T(x) for x in a]
            a=[T(x) for x in a]
            for m2 in B:
                lam2,p2,s2,mx2=B[m2]
                if not mid and m2==m1:continue
                X=np.array([[(s2*p2[:,mm])@a[nn] for nn in(0,1)] for mm in(0,1)]);det=X[0,0]*X[1,1]-X[0,1]*X[1,0]
                out.append((det/(abs(X[0,0]*X[1,1])+abs(X[0,1]*X[1,0])),m1,mid,m2,mx1 or mx2,lam1[1]/lam1[0],lam2[1]/lam2[0]))
    return out,{m:B[m][3] for m in B}
if __name__=="__main__":
    N,q,Ly,j=map(int,sys.argv[1:5]);r=float(sys.argv[5]);f=lambda m:f"{m:0{Ly}b}"
    for b in map(float,sys.argv[6].split(',')):
        out,mixed=scan(N,q,Ly,j,hat(N,b),hat(N,b*r));out.sort(key=lambda x:x[0]);w=out[0];neg=sum(x[0]<0 for x in out)
        print(f"Z{N} q={q} Ly={Ly} j={j} r={r} β={b}: uniform strips with both signs m={[f(m) for m in mixed if mixed[m]]} | min det={w[0]:.3e} ({f(w[1])}|{','.join(map(f,w[2]))}|{f(w[3])}, μ={w[5]:.3f},{w[6]:.3f}) negative: {neg}/{len(out)}",flush=True)
