"""長い帯（断面 Ly、上下1層、自由境界。中ほどは列の模様 m が d 列続く）の両端に、k 列ずつ任意の形 G, G' を置き、
左端で1マス x、右端で1マス x' を足すときの D を、転送行列のスペクトル分解で全部の (G,x,G',x',d) について出す。
Z(G,G';d)=Σ_n λ_n^d e_n(G)e_n(G')。ne 個のモードで打ち切るので、打ち切りの大きさ (λ_ne/λ_1)^d が小さい d だけを報告する。
使い方: long.py N q Ly m k r ne β1,β2,...   出力は各 β で「min_d,pairs D/(λ1/λ0)^d」と、最初に負になる d"""
import sys,numpy as np
from scipy.sparse.linalg import LinearOperator,eigsh
from col import hat
from asym import setup
def run(N,q,Ly,m,k,h,c,ne,dmax=60):
    col,end,T,P=setup(N,q,Ly,h,c);s=np.sqrt(col[m]);n=len(s)
    op=LinearOperator((n,n),matvec=lambda v:P(s*T(s*P(v.ravel()))),dtype=float)
    lam,psi=eigsh(op,k=ne,which='LA',tol=1e-14);o=np.argsort(-lam);lam=lam[o];psi=psi[:,o]
    if psi[:,0].sum()<0:psi[:,0]*=-1
    G=2**(k*Ly);R=np.empty((G,ne-1))
    def rec(x,v,mask):
        if x==k:
            p=(s*T(v))@psi;R[mask]=p[1:]/p[0];return
        for g in range(2**Ly):rec(x+1,(end if x==0 else T(v))*col[g],mask|g<<(x*Ly))
    rec(0,None,0)
    mu=lam[1:]/lam[0];nb=k*Ly
    st=[(g,g|1<<b) for g in range(G) for b in range(nb) if not g>>b&1];a=np.array([x[0] for x in st]);b=np.array([x[1] for x in st])
    res=[]
    for d in range(dmax+1):
        if (mu[-1]/mu[0])**d>1e-9 or mu[0]**d<1e-250:continue
        w=mu**d;S=lambda x,y:(R[x]*w)@R[y].T
        S00,S11,S10,S01=S(a,a),S(b,b),S(b,a),S(a,b)
        D=((R[b]-R[a])*w)@(R[b]-R[a]).T
        for X,sg in((S11,1),(S00,1),(S10,-1),(S01,-1)):D+=sg*(np.log1p(X)-X)
        i=D.argmin();p,qq=np.unravel_index(i,D.shape);res.append((d,D.min()/w[0],D.max()/w[0],st[p],st[qq]))
    return mu,res
if __name__=="__main__":
    N,q,Ly,m,k=map(int,sys.argv[1:6]);r=float(sys.argv[6]);ne=int(sys.argv[7])
    f=lambda t:f"{t[0]:0{k*Ly}b}+{(t[0]^t[1]).bit_length()-1}"
    for b in map(float,sys.argv[8].split(',')):
        mu,res=run(N,q,Ly,m,k,hat(N,b),hat(N,b*r),ne);neg=[x for x in res if x[1]<0];best=min(res,key=lambda x:x[1])
        print(f"Z{N} q={q} Ly={Ly} m={m:0{Ly}b} k={k} r={r} β={b}: μ1,μ2={mu[0]:.4f},{mu[1]:.4f} d={res[0][0]}..{res[-1][0]} | min D/μ1^d={best[1]:.3e} (d={best[0]}, left {f(best[3])} right {f(best[4])}; max {best[2]:.2e}) | "+(f"**negative: d={neg[0][0]}..{neg[-1][0]}**" if neg else "none negative"),flush=True)
