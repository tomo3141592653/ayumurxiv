"""企画書の数の確かめ（数秒、numpy/scipy だけ）。
1. 状態数: 自由フェルミオン(NS, c=1/2)とボソン(c=1)で log D(H) ~ 2π√(cH/6)、比 log D(2H)/(2 log D(H)) → 1/√2 (c が消える)
2. 木の計量: 内部の頂点の置き方の最小 = 切り方の重みつき和（ランダムな網、全数）
3. ユークリッドの正三角形: 星 √3、同じエントロピーの三角の網 3/2
"""
import numpy as np, itertools, math
from scipy.optimize import minimize
rng=np.random.default_rng(0)

def logD(N, kind):
    # フェルミオンはエネルギーを2倍した奇数 1,3,5..（N も2倍単位）。大きい数なので float の指数を外へ出す
    a=np.zeros(N+1); a[0]=1.; off=0.
    parts=range(1,N+1,2) if kind=="fermion" else range(1,N+1)
    for p in parts:
        if kind=="fermion": a[p:]=a[p:]+a[:-p].copy()
        else:
            for r in range(p): a[r::p]=np.cumsum(a[r::p])
        m=a.max()
        if m>1e200: a/=m; off+=math.log(m)
    return off+np.log(np.cumsum(a))
print("1. 状態数")
for kind,c,s in (("fermion",.5,2),("boson",1.,1)):
    N=3000*s; L=logD(N,kind)
    for H in (375,750,1500):
        l1,l2=L[H*s],L[2*H*s]
        print(f"  {kind:8s} H={H:5d} logD/2π√(cH/6)={l1/(2*math.pi*math.sqrt(c*H/6)):.4f}  logD(2H)/(2logD(H))={l2/(2*l1):.4f} (1/√2={2**-.5:.4f})")

print("2. 木の計量（端 4、内部 3、木 = ((0,1),(2,3)) の枝 5 本）")
# 木の頂点 0..3 葉, 4,5 内部。枝の長さ th
worst=0
for trial in range(40):
    W=np.triu(rng.random((7,7))*(rng.random((7,7))<.7),1); W=W+W.T
    th=rng.random(5); edges=[(0,4),(1,4),(2,5),(3,5),(4,5)]
    d=np.full((6,6),9e9); np.fill_diagonal(d,0)
    for (u,v),t in zip(edges,th): d[u,v]=d[v,u]=t
    for k in range(6): d=np.minimum(d,d[:,[k]]+d[[k],:])
    best=min(sum(W[i,j]*d[p[i],p[j]] for i in range(7) for j in range(i))
             for q in itertools.product(range(6),repeat=3) for p in [(0,1,2,3)+q])
    def mc(A):
        r=9e9
        for s in itertools.product((0,1),repeat=3):
            x=[int(i in A) for i in range(4)]+list(s)
            r=min(r,sum(W[i,j] for i in range(7) for j in range(i) if x[i]!=x[j]))
        return r
    cut=sum(t*mc(A) for t,A in zip(th,[{0},{1},{2},{3},{0,1}]))
    worst=max(worst,abs(best-cut))
print("  |最小の置き方 − Σθ_b MinCut_b| の最大 =",worst)

print("3. 正三角形")
P=np.array([[0,0],[1,0],[.5,3**.5/2]])
r=minimize(lambda z:np.linalg.norm(P-z,axis=1).sum(),[.3,.2],tol=1e-12)
print(f"  星（ハール乱数1個）{r.fun:.6f} = √3 {3**.5:.6f} / 三角の網（重み1/2）1.5 / 比 {r.fun/1.5:.6f}")
