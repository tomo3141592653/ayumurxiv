"""独立な検算: 双対を通さず、磁束 F（mod N で各双対頂点の発散0、自由境界）を直接数える。2x2x… の小さい系は小さすぎるので、
面 1×n の帯（上下1層ずつ）で、charge_ssa.py の値と突き合わせる。もう一つ、実際のリンク変数の和でも W を計算（Z4, 小さい箱）。"""
import itertools,numpy as np
from charge_ssa import *
def flux(N,n,b,bc,q):
    """1×n の面、双対頂点 2n 個。双対スピンを直接 N^(2n) 通り足す（対称性も転送行列も使わない）。b,bc: 作用の {k:β}"""
    h=hat(N,b);c=hat(N,bc);k=2*n;S=np.array(np.meshgrid(*[range(N)]*k,indexing='ij')).reshape(k,-1);w=np.ones(S.shape[1])
    for s in(0,n):
        for i in range(n):
            w*=h[S[s+i]]**(3+(i==0)+(i==n-1))      # 外側（上下面・側面・端）
            if i+1<n:w*=h[(S[s+i]-S[s+i+1])%N]
    out=np.empty((2,)*n)
    for A in itertools.product((0,1),repeat=n):
        u=w.copy()
        for i in range(n):u*=c[(S[i]-S[n+i]+q*A[i])%N]
        out[A]=np.log(u.sum())
    return out-out[(0,)*n]
def links(N,b,q,fl):
    """リンク変数の直接の和。1x2x1 の立方体2個の箱（頂点 2x3x2、自由境界）。面の列は中段でなく x=一定の内側の面1枚"""
    V=list(itertools.product(range(2),range(3),range(2)));L={}
    for v in V:
        for m in range(3):
            u=list(v);u[m]+=1
            if tuple(u) in V:L[v,m]=len(L)
    P=[]
    for v in V:
        for m,l in((0,1),(0,2),(1,2)):
            a=list(v);a[m]+=1;c=list(v);c[l]+=1;a=tuple(a);c=tuple(c)
            if (v,m) in L and (v,l) in L and (a,l) in L and (c,m) in L:P.append((v,m,l,(L[v,m],L[a,l],L[c,m],L[v,l])))
    # 木ゲージ
    par={v:v for v in V}
    def f(x):
        while par[x]!=x:x=par[x]
        return x
    free=[]
    for (v,m),i in L.items():
        u=list(v);u[m]+=1;a,c=f(v),f(tuple(u))
        if a!=c:par[a]=c
        else:free.append(i)
    th=np.zeros((len(L),N**len(free)),np.int8);g=np.array(np.meshgrid(*[range(N)]*len(free),indexing='ij')).reshape(len(free),-1)
    for i,x in zip(free,g):th[i]=x
    e=np.zeros(g.shape[1]);F={}
    for v,m,l,(a,c,d,h) in P:
        x=(th[a]+th[c]-th[d]-th[h])%N;F[v,m,l]=x;e+=b*(np.cos(2*np.pi*x/N)-1)
    w=np.exp(e);return [(w*np.cos(2*np.pi*q*sum(F[p] for p in ps)/N)).sum()/w.sum() for ps in fl]
if __name__=="__main__":
    for N,n,b,bc,q in((8,3,{1:4.},{1:.04},4),(4,5,{1:2.},{1:.5},2),(6,3,{1:3.},{1:.03},3)):
        h=hat(N,b);c=hat(N,bc);v=state(N,1,n,1,lambda *a:h,lambda *a:h,None)
        L=logW(v,N,n,lambda a:c,q);L=L-L.flat[0];M=flux(N,n,b,bc,q);print(f"Z{N} 1x{n} q={q}: 二つの計算の差 {abs(L-M).max():.1e}  最小のD {worst(M)}")
    # W_2^{Z4}(β) = W_1^{Z2}(β/2)^2 をリンク変数の和で
    fl=[[((0,0,0),0,2)],[((0,1,0),0,2)],[((0,0,0),0,1),((0,1,0),0,1)]]
    for b in(.4,1.,2.5):print("リンクの和 β=%g"%b,*["%.12f %.12f"%(x,y*y) for x,y in zip(links(4,b,2,fl),links(2,b/2,1,fl))],sep=" | ")
