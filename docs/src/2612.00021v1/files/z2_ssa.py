"""3次元 Z2 格子ゲージ理論で、平面内の任意の領域 A のウィルソンループ W(∂A) を厳密に計算し、
強劣加法性 W(A)W(B) <= W(A∪B)W(A∩B) を全部の領域で確かめる。
双対イジング: 平面の上下に depth 層ずつ（鏡映対称）。A を貫くボンドの符号を反転した分配関数の比が W。
全 A を一度に: C(t)=sum_s v(s)v(st) を Walsh 変換で作り、a=±1 の外場で変換する。"""
import numpy as np, itertools, sys
def wht(x,n):
    x=x.reshape((2,)*n)
    for k in range(n):
        a=np.take(x,0,k);b=np.take(x,1,k);x=np.stack([a+b,a-b],k)
    return x.reshape(-1)
def site(x,n,M):
    x=x.reshape((2,)*n)
    for k in range(n): x=np.moveaxis(np.tensordot(M,x,(1,k)),0,k)
    return x.reshape(-1)
def run(Lx,Ly,depth,K,rng=None):
    n=Lx*Ly; idx=np.arange(2**n)
    sp=[1-2*((idx>>(n-1-k))&1) for k in range(n)]
    # rng があれば結合を場所ごとに変える（強磁性のまま）
    E=np.zeros(2**n)
    for x in range(Lx):
        for y in range(Ly):
            i=x*Ly+y
            if x+1<Lx: E+=K*(1 if rng is None else rng.uniform(.2,2))*sp[i]*sp[i+Ly]
            if y+1<Ly: E+=K*(1 if rng is None else rng.uniform(.2,2))*sp[i]*sp[i+1]
    D=np.exp(E-E.max()); M=np.array([[np.exp(K),np.exp(-K)],[np.exp(-K),np.exp(K)]])
    v=D.copy()
    for _ in range(depth-1): v=D*site(v,n,M); v/=v.max()
    C=wht(wht(v,n)**2,n)/2**n              # C(t)
    W=site(C,n,np.array([[np.exp(K),np.exp(-K)],[np.exp(-K),np.exp(K)]])) # 行: a=+1(外), a=-1(A内)
    W/=W[0]; lw=np.log(W); worst=np.inf
    for i,j in itertools.combinations(range(n),2):
        bi,bj=1<<i,1<<j; A=idx[(idx&bi==0)&(idx&bj==0)]
        worst=min(worst,(lw[A]+lw[A|bi|bj]-lw[A|bi]-lw[A|bj]).min())
    return worst,W[-1]
if __name__=="__main__":
    for K in (.05,.1,.2,.2217,.3,.5):
        for d in (1,3): print("4x4 depth",d,"K",K,"min[log W∪W∩/WAWB]=%.3e  W(全体)=%.3e"%run(4,4,d,K),flush=True)
    r=np.random.default_rng(0)
    print("乱れた結合 20通りの最小: %.3e"%min(run(3,4,2,.25,r)[0] for _ in range(20)))
