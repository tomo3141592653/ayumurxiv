"""Z_N 電荷 q、平面 Lx×Ly・上下1層・自由境界（外の双対スピンは 0）の箱で、全 2^(Lx·Ly) 領域の log W を
列ごとの転送行列（状態 = 列の上 Ly 個と下 Ly 個の双対スピン）で出し、2マスを足す局所条件の全部で D の最小を返す。
使い方: col.py N q Lx Ly r β1,β2,...   （r は面のプラケットだけ結合を r 倍。等方は 1）"""
import sys,numpy as np
import os
def hat(N,b):
    """双対スピンの差 s の重み（ŵ(0)=1）。環境変数 ACTION=villain で Villain 作用 w(f)=Σ_n exp(−(β/2)(2π(f/N+n))²)"""
    f=np.arange(N)
    if os.environ.get("ACTION")=="villain":w=sum(np.exp(-b/2*(2*np.pi*(f/N+n))**2) for n in range(-6,7))
    else:w=np.exp(b*(np.cos(2*np.pi*f/N)-1))
    h=np.array([(w*np.cos(2*np.pi*s*f/N)).sum() for s in f]);return h/h[0]
def allW(N,q,Lx,Ly,h,c):
    n=2*Ly;S=np.indices((N,)*n).reshape(n,-1)          # 軸 2y が上、2y+1 が下
    base=np.ones(N**n)
    for y in range(Ly):
        for t in(0,1):
            base=base*h[S[2*y+t]]**(1+(y==0)+(y==Ly-1))  # 天井（底）と外側の壁
            if y+1<Ly:base=base*h[(S[2*y+t]-S[2*y+2+t])%N]
    end=np.ones(N**n)
    for a in range(n):end=end*h[S[a]]
    pl=[[c[(S[2*y]-S[2*y+1]+q*s)%N] for s in(0,1)] for y in range(Ly)]
    col=[]
    for m in range(2**Ly):
        x=base.copy()
        for y in range(Ly):x=x*pl[y][m>>y&1]
        col.append(x)
    k=np.arange(N);Wm=h[(k[:,None]-k[None])%N]
    def T(v):
        for _ in range(n):v=(Wm@v.reshape(N,-1)).T.ravel()
        return v
    out=np.empty(2**(Lx*Ly))
    def rec(x,v,lg,mask):
        for m in range(2**Ly):
            u=(end*col[m] if x==0 else T(v)*col[m]);mk=mask|m<<(x*Ly)
            if x==Lx-1:out[mk]=lg+np.log((u*end).sum())
            else:
                s=u.max();rec(x+1,u/s,lg+np.log(s),mk)
    rec(0,None,0.,0);return out.reshape((2,)*(Lx*Ly))    # 軸の順は mask の上位ビットから
def worst(L,tol=1e-10):
    n=L.ndim;m=(9,);cnt=0
    for i in range(n):
        for j in range(i):
            t=np.moveaxis(L,(i,j),(0,1));D=t[1,1]+t[0,0]-t[1,0]-t[0,1];a=D.argmin();cnt+=(D<-tol).sum()
            if D.flat[a]<m[0]:m=(D.flat[a],(n-1-i,n-1-j),''.join(map(str,map(int,np.unravel_index(a,D.shape)))))
    return m+(int(cnt),)
if __name__=="__main__":
    N,q,Lx,Ly=map(int,sys.argv[1:5]);r=float(sys.argv[5])
    for b in map(float,sys.argv[6].split(',')):
        L=allW(N,q,Lx,Ly,hat(N,b),hat(N,b*r));w=worst(L)
        print(f"Z{N} q={q} {Lx}x{Ly} r={r} β={b}: min D={w[0]:.3e} pair={w[1]} others={w[2]} number of violations (<-1e-10)={w[3]}",flush=True)
