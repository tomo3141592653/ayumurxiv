"""手で書ける族 W_n: 一辺 n 点の三角格子(重み w)、各辺の n 点から向かいの端へ重み1の線。
T は整数計画(小さい n は全探索)、E は位置の凸最小化。 使い方: mesh_family.py [w]"""
import sys, math, itertools, numpy as np
from scipy.optimize import minimize, milp, LinearConstraint, Bounds
from scipy.sparse import lil_matrix, csr_matrix
w=float(sys.argv[1]) if len(sys.argv)>1 else .5
U=np.array([[0,1],[-math.sqrt(3)/2,-.5],[math.sqrt(3)/2,-.5]])  # 端の方向。端は U/sqrt3
def net(n,w=w):
    k=n-1; P=[(i,j,k-i-j) for i in range(n) for j in range(n-i)]; ix={p:t for t,p in enumerate(P)}
    E=[(ix[p],ix[q],w) for p in P for d in ((1,-1,0),(1,0,-1),(0,1,-1)) for q in [tuple(a+b for a,b in zip(p,d))] if q in ix]
    C=[(ix[p],c,1.) for p in P for c in range(3) if p[c]==0]
    return P,E,C
def T(n,w=w):
    P,E,C=net(n,w); N=len(P); m=len(E); A=lil_matrix((6*m+N,3*N+m)); lo=np.zeros(6*m+N); hi=np.full(6*m+N,np.inf); r=0
    for e,(u,v,_) in enumerate(E):
        for q in range(3):
            for s in (1,-1): A[r,3*N+e]=1; A[r,3*u+q]=-s; A[r,3*v+q]=s; r+=1
    for v in range(N): A[r,3*v:3*v+3]=1; lo[r]=hi[r]=1; r+=1
    c=np.r_[np.zeros(3*N),[x[2] for x in E]]
    for v,q,a in C: c[3*v+q]-=a
    z=milp(c,constraints=LinearConstraint(csr_matrix(A),lo,hi),bounds=Bounds(0,1),integrality=np.r_[np.ones(3*N),np.zeros(m)])
    return z.fun+sum(a for *_,a in C), z.mip_dual_bound+sum(a for *_,a in C)
def E(n,w=w):
    P,Ed,C=net(n,w); X0=-(np.array(P)-(n-1)/3)@U*.1/n; X0=X0.ravel()
    I=np.array([(a,b) for a,b,_ in Ed]).reshape(-1,2).astype(int); J=np.array([(a,b) for a,b,_ in C])
    def f(x,ep=1e-9):
        X=x.reshape(-1,2); G=np.zeros_like(X); s=0
        for D,W,a,b in ((X[I[:,0]]-X[I[:,1]],w,I[:,0],I[:,1]),(X[J[:,0]]-U[J[:,1]]/math.sqrt(3),1.,J[:,0],None)):
            if not len(D): continue
            r=np.sqrt((D**2).sum(1)+ep**2); s+=W*r.sum(); np.add.at(G,a,W*D/r[:,None])
            if b is not None: np.add.at(G,b,-W*D/r[:,None])
        return s,G.ravel()
    z=minimize(f,X0,jac=True,method='L-BFGS-B',options=dict(maxiter=50000,maxfun=100000,ftol=1e-15,gtol=1e-10)); return z.fun,z.x.reshape(-1,2)
if __name__=='__main__':
    for n in (1,2,3,4,5,6,8,10,12,16,24,32,48):
        e,_=E(n); t=T(n) if n<=12 else (2*n,2*n)
        print(n,'頂点',n*(n+1)//2+3,'T',round(t[0],6),'下界',round(t[1],6),'E %.7f'%e,'T/E %.7f'%(t[1]/e),'' if n<=12 else '(T=2n を仮定)',flush=True)
