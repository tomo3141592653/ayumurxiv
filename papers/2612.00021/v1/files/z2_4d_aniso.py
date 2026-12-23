"""4次元 Z2: 並進対称だが向きで結合が違う格子で、強劣加法性が破れるかを探す。
K は双対のイジング型の結合。向きは xy / xz,yz / xt,yt / zt（zt が A を貫く側）。FFT を使わない直接の行列和で検算する。"""
import numpy as np, itertools, sys, time
def lat(Lx,Ly):
    S=[(x,y) for x in range(Lx) for y in range(Ly)]; L={('z',)+s:i for i,s in enumerate(S)}
    for z in (0,1):
        for x,y in S:
            if x+1<Lx:L['x',x,y,z]=len(L)
            if y+1<Ly:L['y',x,y,z]=len(L)
    V=[];H=[]
    for x,y in S:
        if x+1<Lx:V.append([L['x',x,y,0],L['z',x+1,y],L['x',x,y,1],L['z',x,y]])
        if y+1<Ly:V.append([L['y',x,y,0],L['z',x,y+1],L['y',x,y,1],L['z',x,y]])
        if x+1<Lx and y+1<Ly:
            for z in (0,1):H.append([L['x',x,y,z],L['y',x+1,y,z],L['x',x,y+1,z],L['y',x,y,z]])
    n=len(L);b=np.arange(2**n);s=[1-2*((b>>i)&1) for i in range(n)]
    f=lambda P:sum((np.prod([s[l] for l in p],0) for p in P),np.zeros(2**n))
    return n,len(S),s,f(V),f(H)
def wht(x,n):
    x=x.copy()
    for a in range(n):
        x=x.reshape(-1,2,2**a);x=np.stack([x[:,0]+x[:,1],x[:,0]-x[:,1]],1).reshape(-1)
    return x
def site(x,n,K):
    c,d=np.exp(K),np.exp(-K)
    for a in range(n):
        k=K[a] if np.ndim(K) else K
        x=x.reshape(-1,2,2**a);x=np.stack([x[:,0]*np.exp(k)+x[:,1]*np.exp(-k),x[:,0]*np.exp(-k)+x[:,1]*np.exp(k)],1).reshape(-1)
    return x
def allW(G,Kxy,Kxz,Kxt,Kzt,depth):
    n,m,s,V,H=G; KK=np.array([Kzt]*m+[Kxt]*(n-m))
    D=np.exp(Kxz*(V-V.max())+Kxy*(H-H.max()));v=D.copy()
    for _ in range(depth-1):v=D*site(v,n,KK);v/=v.max()
    C=wht(wht(v,n)**2,n);C/=C[0]
    W=C*np.exp(Kxt*sum(s[l] for l in range(m,n)))
    X=W.reshape(-1,2**m).sum(0)
    return v,site(X,m,Kzt)
def worst(W,m):
    lw=np.log(W);idx=np.arange(2**m);w=(9,)
    for i,j in itertools.combinations(range(m),2):
        A=idx[(idx>>i&1==0)&(idx>>j&1==0)];d=lw[A]+lw[A|1<<i|1<<j]-lw[A|1<<i]-lw[A|1<<j];k=d.argmin()
        if d[k]<w[0]:w=(d[k],i,j,bin(A[k]))
    return w
if __name__=="__main__":
    rng=np.random.default_rng(0)
    G=lat(2,2)
    for depth in (1,3):
        t=time.time();o=[]
        while time.time()-t<12:
            K=np.exp(rng.uniform(np.log(.05),np.log(2.5),4));_,W=allW(G,*K,depth);o.append((worst(W,4),K.round(3)))
        o.sort(key=lambda r:r[0][0]);bad=sum(r[0][0]<-1e-10 for r in o);print("2x2 depth",depth,len(o),"回 違反",bad,"最小",o[0],flush=True)
    K=o[0][1];n,m,s,V,H=G;v,W=allW(G,*K,1)
    E=K[2]*sum(np.outer(s[l],s[l]) for l in range(m,n));base=v[:,None]*v[None]*np.exp(E);X=[]
    for A in range(16):X.append((base*np.exp(K[3]*sum((-1 if A>>l&1 else 1)*np.outer(s[l],s[l]) for l in range(m)))).sum())
    print("直接和との最大の相対差 %.1e"%np.abs(np.array(X)/X[0]/(W/W[0])-1).max())
    G=lat(2,3)
    for iso in (True,False):
        t=time.time();o=[]
        while time.time()-t<15:
            K=np.exp(rng.uniform(np.log(.05),np.log(2),4))
            if iso:K[:]=K[0]
            dp=int(rng.integers(1,3));_,W=allW(G,*K,dp);o.append((worst(W,6),dp,K.round(3)))
        o.sort(key=lambda r:r[0][0]);print("2x3 等方" if iso else "2x3 向き違い",len(o),"回 違反",sum(r[0][0]<-1e-10 for r in o),"最小",o[0],flush=True)
