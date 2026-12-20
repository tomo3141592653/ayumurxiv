"""T/E を交互に上げる: 位置を止めて重みを最適化(列生成の線形計画) ⇔ 重みを止めて位置を最適化(凸)。点の場所は格子に縛られない。
使い方: alt.py n 回数 [候補の辺を何本の近い点まで]  (mesh_family の W_n から始める)"""
import sys, math, time, itertools, numpy as np
from scipy.optimize import linprog, milp, minimize, LinearConstraint, Bounds
from scipy.sparse import lil_matrix, csr_matrix
sys.argv,av=[sys.argv[0]],sys.argv
from mesh_family import net, E as Emin, U
n=int(av[1]); R=int(av[2]); near=int(av[3]) if len(av)>3 else 12
P,E0,C0=net(n,.5); e0,X=Emin(n,.5); NP=len(P); V=U/math.sqrt(3); X=np.r_[X,V]; n0=NP+3; Tm=[NP,NP+1,NP+2]
W={}
for a,b,c in E0: W[tuple(sorted((a,b)))]=c
for a,b,c in C0: W[(a,NP+b)]=c
def geo(X,w,I):
    free=np.arange(NP)
    def f(y,ep=1e-9):
        Z=X.copy(); Z[:NP]=y.reshape(-1,2); D=Z[I[:,0]]-Z[I[:,1]]; r=np.sqrt((D**2).sum(1)+ep**2); G=np.zeros_like(Z)
        np.add.at(G,I[:,0],(w/r)[:,None]*D); np.add.at(G,I[:,1],-(w/r)[:,None]*D); return w@r,G[:NP].ravel()
    z=minimize(f,X[:NP].ravel(),jac=True,method='L-BFGS-B',options=dict(maxiter=30000,maxfun=60000,ftol=1e-15,gtol=1e-11)); Y=X.copy(); Y[:NP]=z.x.reshape(-1,2); return z.fun,Y
def cut(w,I):
    m=len(I); A=lil_matrix((6*m+n0,3*n0+m)); lo=np.zeros(6*m+n0); hi=np.full(6*m+n0,np.inf); r=0
    for e,(u,v) in enumerate(I):
        for q in range(3):
            for s in (1,-1): A[r,3*n0+e]=1; A[r,3*u+q]=-s; A[r,3*v+q]=s; r+=1
    for v in range(n0): A[r,3*v:3*v+3]=1; lo[r]=hi[r]=1; r+=1
    lb=np.zeros(3*n0+m)
    for q,t in enumerate(Tm): lb[3*t+q]=1
    z=milp(np.r_[np.zeros(3*n0),w],constraints=LinearConstraint(csr_matrix(A),lo,hi),bounds=Bounds(lb,1),integrality=np.r_[np.ones(3*n0),np.zeros(m)],options=dict(mip_rel_gap=1e-8))
    return z.x[:3*n0].reshape(n0,3).argmax(1), z.mip_dual_bound
labs=[]; seen=set(); t0=time.time(); best=0
# 対称: (i,j,l) の置換で点を動かす
ix={p:t for t,p in enumerate(P)}; perm=[]
for s in itertools.permutations(range(3)):
    g=np.empty(n0,int)
    for v,p in enumerate(P): g[v]=ix[tuple(p[s[i]] for i in range(3))]
    for i in range(3): g[NP+s[i]]=NP+i
    perm.append((g,s))
def add(l):
    k=0
    for g,s in perm:
        q=np.empty(n0,int)
        for v in range(n0): q[g[v]]=s.index(l[v])
        if any(q[Tm[i]]!=i for i in range(3)): continue
        if q.tobytes() not in seen: seen.add(q.tobytes()); labs.append(q); k+=1
    return k
for c in range(3): l=np.full(n0,c); l[NP:]=range(3); add(l)
for rd in range(R):
    D=np.linalg.norm(X[:,None]-X[None],axis=2); S=set(W)
    for v in range(NP):
        for u in np.argsort(D[v])[1:near+1]: S.add(tuple(sorted((v,int(u)))))
        for t in Tm: S.add((v,t))
    S|={tuple(sorted((int(g[a]),int(g[b])))) for a,b in S for g,_ in perm}; I=np.array(sorted(S)); L=D[I[:,0],I[:,1]]; m=len(I); L=np.maximum(L,1e-9)
    while 1:
        C=np.array([(l[I[:,0]]!=l[I[:,1]]) for l in labs]).T.astype(float); K=C.shape[1]
        r=linprog(np.r_[np.zeros(K),1],A_ub=np.c_[C,-L],b_ub=np.zeros(m),A_eq=np.r_[np.ones(K),0][None],b_eq=[1],bounds=[(0,None)]*K+[(None,None)],method='highs')
        w=np.maximum(-r.ineqlin.marginals,0); w/=w@L
        # 対称化
        d={tuple(e):i for i,e in enumerate(I)}; w=sum(w[[d[tuple(sorted((int(g[a]),int(g[b]))))] for a,b in I]] for g,_ in perm)/6
        l,val=cut(w,I)
        if val>r.fun-1e-7 or add(l)==0: break
    e,X2=geo(X,w,I); new=val/e
    print(rd,'頂点',n0,'候補辺',m,'使った辺',int((w>1e-8).sum()),'切り方',K,'固定位置の値 %.7f'%r.fun,'T/E %.7f'%new,f'{time.time()-t0:.0f}s',flush=True)
    if new>best: best=new; np.savez(f'results/alt_{n}.npz',w=w,I=I,X=X2)
    if new<best+1e-8 and rd>2: break
    X=X2; W={tuple(e):c for e,c in zip(I,w) if c>1e-9}
