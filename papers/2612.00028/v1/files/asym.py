"""遠く離れた2マスの D の符号を、転送行列の固有ベクトルで決める。
帯（断面 Ly、上下1層、自由境界）の中ほどが同じ列の模様 m（ビット y が立つ = その行が領域に入る）で長く続くとき、
Z = Σ_n λ_n^d ⟨左端, ψ_n⟩⟨右端, ψ_n⟩。左端に1マス足す効果は ρ_n(G)=⟨端 G,ψ_n⟩/⟨端 G,ψ_0⟩ の変化で、
d→∞ の D ≈ (λ_1/λ_0)^d·[ρ_1(G+x)−ρ_1(G)]·[ρ_1(G'+x')−ρ_1(G')]。
ρ_1 が端の形 G を大きくしていくとき単調でなければ（増える1歩と減る1歩があれば）、十分長い帯で D<0。
使い方: asym.py N q Ly m k r β1,β2,...   k=端の列の数（端の形は 2^(k·Ly) 通り全部）"""
import sys,numpy as np
from scipy.sparse.linalg import LinearOperator,eigsh
from col import hat
import os
DEP=int(os.environ.get('DEP','1'))   # 面の上下の層の数（環境変数 DEP）
def setup(N,q,Ly,h,c):
    D=DEP;n=2*Ly*D;S=np.indices((N,)*n,dtype=np.int8).reshape(n,-1);ax=lambda y,t,l:(2*y+t)*D+l   # t=0 が上、l=0 が面に接する層
    base=np.ones(N**n)
    for y in range(Ly):
        for t in(0,1):
            for l in range(D):
                base=base*h[S[ax(y,t,l)]]**((y==0)+(y==Ly-1)+(l==D-1))  # 外側の壁と天井（底）
                if y+1<Ly:base=base*h[(S[ax(y,t,l)]-S[ax(y+1,t,l)])%N]
                if l+1<D:base=base*h[(S[ax(y,t,l)]-S[ax(y,t,l+1)])%N]
    end=np.ones(N**n)
    for a in range(n):end=end*h[S[a]]
    col=[]
    for m in range(2**Ly):
        x=base.copy()
        for y in range(Ly):x=x*c[(S[ax(y,0,0)]-S[ax(y,1,0)]+q*(m>>y&1))%N]
        col.append(x)
    k=np.arange(N);Wm=h[(k[:,None]-k[None])%N]
    def T(v):
        for _ in range(n):v=(Wm@v.reshape(N,-1)).T.ravel()
        return v
    # 対称性: 上下の入れ替えと電荷共役（端のベクトルはどちらでも不変）
    idx=np.arange(N**n,dtype=np.int32).reshape((N,)*n);perm=list(range(n))
    for y in range(Ly):
        for l in range(D):perm[ax(y,0,l)],perm[ax(y,1,l)]=ax(y,1,l),ax(y,0,l)
    sw=idx.transpose(perm).ravel();cj=idx[tuple(np.ix_(*[(-np.arange(N))%N]*n))].ravel()
    # 2q≡0 なら上下の入れ替えと電荷共役が別々に対称。そうでなければ二つを合わせたものだけ
    P=(lambda v:(v+v[sw]+v[cj]+v[sw][cj])/4) if 2*q%N==0 else (lambda v:(v+v[sw][cj])/2)
    return col,end,T,P
def modes(col,T,P,m,ne=4):
    s=np.sqrt(col[m]);op=LinearOperator((len(s),)*2,matvec=lambda v:P(s*T(s*P(v.ravel()))),dtype=float)
    lam,psi=eigsh(op,k=ne,which='LA',tol=1e-13);o=np.argsort(-lam);return lam[o],psi[:,o],s
def rhos(N,q,Ly,m,k,h,c,ne=4):
    col,end,T,P=setup(N,q,Ly,h,c);lam,psi,s=modes(col,T,P,m,ne)
    if psi[:,0].sum()<0:psi[:,0]*=-1
    out={}
    def rec(x,v,mask):
        if x==k:
            p=(s*T(v))@psi;out[mask]=p[1:]/p[0];return
        for g in range(2**Ly):rec(x+1,(end if x==0 else T(v))*col[g],mask|g<<(x*Ly))
    rec(0,None,0);return lam,out
def steps(out,nb,mode):
    """1マス足す全部の歩みでの ρ の増分の最小と最大"""
    lo=(9,None);hi=(-9,None)
    for G,v in out.items():
        for b in range(nb):
            if not G>>b&1:
                d=out[G|1<<b][mode]-v[mode]
                if d<lo[0]:lo=(d,(G,b))
                if d>hi[0]:hi=(d,(G,b))
    return lo,hi
if __name__=="__main__":
    N,q,Ly,m,k=map(int,sys.argv[1:6]);r=float(sys.argv[6])
    for b in map(float,sys.argv[7].split(',')):
        lam,out=rhos(N,q,Ly,m,k,hat(N,b),hat(N,b*r));s=f"Z{N} q={q} Ly={Ly} m={m:0{Ly}b} k={k} r={r} β={b}: λ/λ0={np.round(lam[1:]/lam[0],5)}"
        for md in range(2):
            lo,hi=steps(out,k*Ly,md);s+=f" | mode{md+1}: increment min={lo[0]:.3e} (G={lo[1][0]:0{k*Ly}b},+{lo[1][1]}) max={hi[0]:.3e} (G={hi[1][0]:0{k*Ly}b},+{hi[1][1]}) {'**both signs**' if lo[0]*hi[0]<-1e-18 and min(-lo[0],hi[0])>1e-9*max(-lo[0],hi[0]) else ''}"
        print(s,flush=True)
