"""Z_N 格子ゲージ（3次元、平面 Lx×Ly、上下 depth 層ずつ、平面について鏡映対称）で、電荷 q のウィルソンループの強劣加法性を全領域で調べる。
双対スピンの和で計算（全部正の項）。作用は w(f)=exp(Σ_k β_k(cos(2πkf/N)-1))、β_k>=0。結合は場所ごとに乱してよい（上下は対称）。
D = log[W(A∪B)W(A∩B)/W(A)W(B)] の最小を、2マスを足す局所条件（全領域の条件と同値）で返す。負なら破れ。"""
import numpy as np
def hat(N,bs):
    """bs: {k:β_k} → 双対スピンの差 s の重み（ŵ(0)=1）"""
    f=np.arange(N);w=np.exp(sum(b*(np.cos(2*np.pi*k*f/N)-1) for k,b in bs.items()))
    h=np.array([(w*np.cos(2*np.pi*s*f/N)).sum() for s in f]);h=np.maximum(h,0);return h/h[0]
def state(N,Lx,Ly,depth,inpl,outer,vert,free=True):
    """上半分の分配関数を平面直上の層のスピンの関数として返す。inpl(層,i,j)/outer(層,i)/vert(層,i) は双対の重み"""
    n=Lx*Ly;k=np.arange(N);d=(k[:,None]-k[None])%N;sh=lambda x,*a:x.reshape([N if i in a else 1 for i in range(n)])
    def layer(l):
        v=np.ones((N,)*n)
        for x in range(Lx):
            for y in range(Ly):
                i=x*Ly+y;o=(x==0)+(x==Lx-1)+(y==0)+(y==Ly-1)
                if free:v=v*sh(outer(l,i)**o,i)
                for j in ([i+Ly] if x+1<Lx else [])+([i+1] if y+1<Ly else []):v=v*sh(inpl(l,i,j)[d],i,j)
        return v
    v=layer(depth-1)
    if free:
        for a in range(n):v=v*sh(outer(depth-1,a),a)
    for l in range(depth-2,-1,-1):
        for a in range(n):v=(v.reshape(N,-1).T@vert(l,a)[d]).reshape((N,)*n)
        v=layer(l)*v;v/=v.max()
    return v.ravel()
def logW(v,N,n,plane,q):
    k=np.arange(N);D=k[:,None]-k[None];out=np.empty(2**n)
    def rec(u,a,m):
        if a==n:out[m]=np.log(u@v);return
        c=plane(a)
        for s in (0,1):rec((c[(D+q*s)%N]@u.reshape(N,-1)).T.ravel(),a+1,m|s<<a)
    rec(v,0,0);return out.reshape((2,)*n).transpose(range(n)[::-1])
def worst(L):
    n=L.ndim;m=(9,)
    for i in range(n):
        for j in range(i):
            t=np.moveaxis(L,(i,j),(0,1));D=t[1,1]+t[0,0]-t[1,0]-t[0,1];a=D.argmin()
            if D.flat[a]<m[0]:m=(D.flat[a],(j,i),''.join(map(str,map(int,np.unravel_index(a,D.shape)))))
    return m
