"""査読: MMI の続き。(3) D=3 静的ゲージの南部・後藤、正方格子の前進差分。A={x},B={y},C={z}, z がセルの角、x=z+e1, y=z+e2。
真のセル b sqrt(1+(x-z)^2+(y-z)^2)、ほかのセルは on-site: x,y に [sqrt(1+2x^2)+sqrt(1+x^2)], z に 2sqrt(1+z^2) (強さ B)。B=b が一様。
(4) 辺だけの重み: K4/K5、kappa 2値、比 MMI/(SSA の余裕の和) を最小化。"""
import numpy as np, itertools
from scipy.optimize import minimize
from numpy.polynomial.legendre import leggauss
def I3(b,B,N=120):
    R=30/(b+B)+9/np.sqrt(b+3*B); u,w=leggauss(N); x=R*u**3; w=w*3*u*u*R   # 原点に点を寄せる
    s=np.sqrt; ox=w*np.exp(-B*(s(1+2*x*x)+s(1+x*x)-2)); oz=w*np.exp(-2*B*(s(1+x*x)-1))
    x0=np.r_[x,0.]; k=lambda a,c,z:np.exp(-b*(s(1+(a-z)**2+(c-z)**2)-1))
    Z={}
    for A in itertools.product((0,1),repeat=3):
        a,wa=(x,ox) if A[0] else (np.zeros(1),np.ones(1)); c,wc=(x,ox) if A[1] else (np.zeros(1),np.ones(1)); z,wz=(x,oz) if A[2] else (np.zeros(1),np.ones(1))
        Z[A]=np.einsum('i,j,k,ijk',wa,wc,wz,k(a[:,None,None],c[None,:,None],z[None,None,:]),optimize=True)
    L=lambda *t:np.log(Z[t]); d=lambda p,q,r,t:L(*p)+L(*q)-L(*r)-L(*t)
    ssa=min(d((1,1,1),(0,0,1),(1,0,1),(0,1,1)),d((1,1,0),(0,0,0),(1,0,0),(0,1,0)))
    return L(1,0,0)+L(0,1,0)+L(0,0,1)+L(1,1,1)-L(1,1,0)-L(1,0,1)-L(0,1,1),ssa
print('(3) b, B, MMI の余裕, SSA の最小'); 
for b,B in ((10,10),(3,3),(1,1),(.3,.3),(.1,.1),(.01,.01),(1,10),(.3,10),(.1,10),(.1,3),(.1,1),(.03,.3)): print(b,B,'%.4e %.4e'%I3(b,B),'| 細かい求積 %.4e'%I3(b,B,200)[0])
def search(m,groups,n,seed,trials,iters):
    rng=np.random.default_rng(seed); E=[(i,j) for i in range(m+1) for j in range(i+1,m+1)]; e=len(E); P=[]
    for i,j in E:
        v=np.zeros(m+1);v[i]+=1;v[j]-=1;P.append(np.outer(v,v)[1:,1:])
    P=np.array(P).reshape(e,-1); C=np.array(list(itertools.product((0,1),repeat=e)))
    U=[sum(c,[]) for r in (1,2,3) for c in itertools.combinations(groups,r)]
    def f(th):
        t=np.clip(th,-10,10); K=np.where(C==0,np.exp(t[:e]),np.exp(t[e:2*e])); p=1/(1+np.exp(-t[2*e:])); pr=np.where(C==0,p,1-p).prod(1)
        M=(K@P).reshape(-1,m,m); a,b,c,ab,ac,bc,abc=[np.log((pr*np.linalg.det(M[:,ix][:,:,ix])**(-n/2)).sum()) for ix in U]
        den=(abc+a-ab-ac)+(abc+b-ab-bc)+(abc+c-ac-bc)+1e-6
        return (a+b+c+abc-ab-ac-bc)/den
    X=[rng.normal(size=3*e)*rng.choice([1,2,4]) for _ in range(trials)]; F=[f(x) for x in X]; i=np.argsort(F)[:3]; best=min(F)
    for k in i:
        r=minimize(f,X[k],method='Powell',options=dict(maxfev=iters)); best=min(best,r.fun)
    return min(F),best
print('(4) (無作為の最小, 最小化後)')
for n in (1,2,6): print('K4 n',n,search(3,[[0],[1],[2]],n,n,2000,4000),flush=True)
for n in (1,4): print('K5 n',n,search(4,[[0,3],[1],[2]],n,n,400,1500),flush=True)
