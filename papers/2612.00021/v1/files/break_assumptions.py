"""証明に効いている仮定を探す。
(a) 上下の鏡映対称を壊す（上下で結合が違う）と強劣加法性は破れるか
(b) n=h-h' の分布 C(n) は高さの順序で FKG の格子条件を満たすか（Z_N は大きな N で整数の高さの代わり）"""
import numpy as np, itertools
rng=np.random.default_rng(1)
def bond(N,b):
    k=np.arange(N); w=np.real(np.fft.fft(np.exp(b*np.cos(2*np.pi*k/N)))); w=np.maximum(w/w[0],1e-300)
    return w[(k[:,None]-k[None])%N]
def layer(N,Lx,Ly,lo,hi):
    n=Lx*Ly; v=np.ones((N,)*n)
    for x in range(Lx):
        for y in range(Ly):
            i=x*Ly+y
            for j in ([i+Ly] if x+1<Lx else [])+([i+1] if y+1<Ly else []):
                b=np.exp(rng.uniform(np.log(lo),np.log(hi)))
                v=v*bond(N,b).reshape([N if a in (i,j) else 1 for a in range(n)])
    return v
def ssa(N,n,u,v,bc,q=1):
    C=np.real(np.fft.ifftn(np.fft.fftn(u)*np.conj(np.fft.fftn(v)))); C/=C.max()
    X=C
    for a in range(n):
        w=bond(N,bc[a])[:,0]; k=np.arange(N)
        X=np.moveaxis(np.tensordot(np.stack([w[k],w[(k+q)%N]]),X,(1,a)),0,a)
    lw=np.log(X/X[(0,)*n]).reshape(-1); idx=np.arange(2**n); worst=np.inf
    for i,j in itertools.combinations(range(n),2):
        bi,bj=1<<i,1<<j; A=idx[(idx&bi==0)&(idx&bj==0)]
        worst=min(worst,(lw[A]+lw[A|bi|bj]-lw[A|bi]-lw[A|bj]).min())
    return worst,C
for N,Lx,Ly,T in ((2,3,3,300),(3,2,3,300),(4,2,3,300),(6,2,3,60)):
    n=Lx*Ly; s=[];a=[]
    for _ in range(T):
        bc=np.exp(rng.uniform(np.log(.1),np.log(4),n))
        u=layer(N,Lx,Ly,.05,6); v=layer(N,Lx,Ly,.05,6)
        s.append(ssa(N,n,u,u,bc)[0]); a.append(ssa(N,n,u,v,bc)[0])
    s=np.array(s);a=np.array(a)
    print(f"Z{N} {Lx}x{Ly} 乱れた結合{T}回: 対称 最小{s.min():.1e} 違反{(s<-1e-10).sum()} / 上下非対称 最小{a.min():.1e} 違反{(a<-1e-10).sum()}",flush=True)
# (b)
N=12;n=4
for b in (.5,1.5,4):
    k=np.arange(N);B=bond(N,b);v=np.einsum('ab,bd,cd,ac->abcd',B,B,B,B)
    C=np.real(np.fft.ifftn(np.abs(np.fft.fftn(v))**2));C/=C.max()
    L=np.log(C);R=range(-2,2);w=(9,None)
    for (i,j,name) in ((0,1,"隣"),(0,3,"対角")):
        for h in itertools.product(R,repeat=4):
            h=list(h);p=h.copy();p[i]+=1;r=h.copy();r[j]+=1;t=p.copy();t[j]+=1
            d=L[tuple(h)]+L[tuple(t)]-L[tuple(p)]-L[tuple(r)]
            if d<w[0]: w=(d,(name,tuple(h)))
    print("高さの格子条件 β=%.1f 最小 %.2e"%(b,w[0]),w[1])
