"""S=-log W が MMI（と5者の巡回不等式）を満たすか。(1) ガウス膜 (2) NG型 sqrt(1+t^2) の膜（4点の輪・直に積分）"""
import numpy as np, itertools, sys
sys.path.insert(0,__file__.rsplit('/',1)[0])
rng=np.random.default_rng(2)
def gauss_S(M):
    return lambda X: .5*np.linalg.slogdet(M[np.ix_(X,X)])[1] if len(X) else 0.
def randM(n):
    G=np.triu(rng.random((n,n))*(rng.random((n,n))<.5),1);G=G+G.T
    return np.diag(G.sum(0)+rng.random(n)*10**rng.uniform(-2,0))-G
def mmi(S,a,b,c):
    u=lambda *t:sorted(sum(t,[]))
    return S(u(a,b))+S(u(a,c))+S(u(b,c))-S(u(a))-S(u(b))-S(u(c))-S(u(a,b,c))
def cyc5(S,P):  # Σ S(i,i+1,i+2) >= Σ S(i,i+1) + S(12345)
    u=lambda *t:sorted(sum(t,[])); g=lambda *k:S(u(*[P[i%5] for i in k]))
    return sum(g(i,i+1,i+2)-g(i,i+1) for i in range(5))-g(0,1,2,3,4)
m=[9,9]
for _ in range(4000):
    M=randM(10);S=gauss_S(M);p=list(map(int,rng.permutation(10)))
    m[0]=min(m[0],mmi(S,p[:3],p[3:6],p[6:9])); m[1]=min(m[1],cyc5(S,[p[2*i:2*i+2] for i in range(5)]))
print('ガウス: MMI の最小',m[0],' 巡回5者の最小',m[1])
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()):
    src=open(__file__.rsplit('/',1)[0]+'/interacting.py').read().split("for name,f in")[0]; exec(src)
rng=np.random.default_rng(3)
for name in ('NG  b*sqrt(1+t^2)','|t|','gauss'):
    f=fam[name]
    for lab,xx,ww in (('実数',x,w),('整数',h,1.)):
        best=(9,)
        for _ in range(150):
            Z=Zs([f(b) for b in 10**rng.uniform(-1,.7,4)],[f(b) for b in 10**rng.uniform(-1,.7,4)],xx,ww)
            S=lambda X:-np.log(Z[tuple(int(i in X) for i in range(4))]/Z[0,0,0,0])
            for a,b,c in itertools.combinations(range(4),3): best=min(best,(mmi(S,[a],[b],[c]),))
            for q in ([[0,1],[2],[3]],[[0,2],[1],[3]],[[0,3],[1],[2]],[[1,2],[0],[3]],[[1,3],[0],[2]],[[2,3],[0],[1]]): best=min(best,(mmi(S,*q),))
        print(name,lab,'MMI の最小',best[0])
