"""査読2: 未解決1。(a) U(1) 一様結合の小さい箱で、すべての (C;i,j) の D の最小。(b) Villain 偶数電荷で結合を無作為＋最適化。"""
import numpy as np, itertools, time
from scipy.special import ive
from scipy.optimize import minimize
W=lambda s,b:ive(np.abs(s),b)/ive(0,b)
V=lambda s,b:np.exp(-s*s/(2*b))
def table(cells,h,b,q,w,S):
    """cells: 面内のマス, h: 上の層の数, 一様結合 b, 自由境界（箱の外に高さ0）。W(A) を全部の A で"""
    vs=[(x,y,z) for z in range(h) for x,y in cells]; ix={v:k for k,v in enumerate(vs)}; n=len(vs); r=np.arange(-S,S+1); R=len(r); v=np.ones((R,)*n)
    sh=lambda k:[R if t==k else 1 for t in range(n)]
    one=w(r,b); two=w(r[:,None]-r[None],b)
    for p,k in ix.items():
        for d in ((1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)):
            t=tuple(np.add(p,d))
            if t[2]<0: continue
            if t in ix:
                if ix[t]>k: v=v*two.reshape([R if a in(k,ix[t]) else 1 for a in range(n)])
            else: v=v*one.reshape(sh(k))
    m=len(cells); T=[w(r[:,None]-r[None]-q*a,b) for a in (0,1)]; out=np.zeros(2**m)
    def rec(k,y,mask):
        if k==m: out[mask]=np.log((v*y).sum()); return
        for a in (0,1): rec(k+1,np.moveaxis(np.tensordot(T[a],y,(1,k)),0,k),mask|a<<k)
    rec(0,v,0); return out-out[0]
def mins(L,m):
    best=(9,)
    for i,j in itertools.combinations(range(m),2):
        for C in range(2**m):
            if C>>i&1 or C>>j&1: continue
            d=L[C|1<<i|1<<j]+L[C]-L[C|1<<i]-L[C|1<<j]; best=min(best,(d,i,j,C))
    return best
row=lambda n:[(x,0) for x in range(n)]
def main():
    t0=time.time()
    for name,cells,h in (('1x3',row(3),1),('1x3 2層',row(3),2),('1x4',row(4),1),('2x2',[(x,y) for x in(0,1) for y in(0,1)],1),('2x3',[(x,y) for x in(0,1,2) for y in(0,1)],1)):
        S0=3 if len(cells)*h>=6 else 6
        for w,wn in ((W,'Wilson'),(V,'Villain')):
            for q in (1,2):
                res=[]
                for b in (.1,.3,.6,1,1.5,2,3,5):
                    if S0==3 and b>2: continue
                    res.append('%g:%.1e'%(b,mins(table(cells,h,b,q,w,S0),len(cells))[0]))
                print(name,wn,'q',q,' '.join(res),flush=True)
    print('時間',time.time()-t0)
    # (b)
    global r; r=np.arange(-7,8)
    def D(th,m,C,q):
        c=np.exp(np.clip(th,-7,5)); g=c[:m];p=c[m:2*m]; e=c[2*m:]; G=np.meshgrid(*[r]*m,indexing='ij')
        E=sum(g[k]*G[k]**2 for k in range(m))+sum(e[t]*(G[i]-G[j])**2 for t,(i,j) in enumerate(itertools.combinations(range(m),2))); v=np.exp(-E/2)
        def L(A):
            y=v
            for k in range(m): y=np.moveaxis(np.tensordot(np.exp(-p[k]*(r[:,None]-r[None]-q*A[k])**2/2),y,(1,k)),0,k)
            return np.log((v*y).sum())
        c=[C]*(m-2); a11,a00,a10,a01=[L([a,b]+c) for a,b in((1,1),(0,0),(1,0),(0,1))]
        return (a11+a00-a10-a01)/(abs(a11-a00)+1e-9), a11+a00-a10-a01
    rng=np.random.default_rng(5)
    for m,C,q in ((2,0,1),(2,0,2),(3,1,1),(3,1,2),(3,0,2),(2,0,4)):
        k=2*m+m*(m-1)//2; f=lambda t:D(t,m,C,q)[0]
        X=[rng.uniform(-6,4,k) for _ in range(1500 if m==2 else 400)]; F=[f(x) for x in X]; o=np.argsort(F)[:2]
        best=min((minimize(f,X[a],method='Nelder-Mead',options=dict(maxfev=2000 if m==2 else 700)) for a in o),key=lambda z:z.fun)
        print('m',m,'C',C,'q',q,'無作為の最小 %.3e 最適化 %.3e D=%.3e'%(min(F),best.fun,D(best.x,m,C,q)[1]),np.round(np.exp(np.clip(best.x,-7,5)),4),'%.0fs'%(time.time()-t0),flush=True)
if __name__=='__main__': main()
