"""alt.py と同じ交互最適化を、任意の点集合から始める。出発点: 格子の解 gap_euclid_N.npz、または W_n に余分な点(端の近くの格子点)を足したもの。
使い方: alt2.py grid FILE 回数 近傍数 ／ alt2.py mesh n 余分な格子の細かさ 回数 近傍数"""
import sys, math, time, itertools, numpy as np
from scipy.optimize import linprog, milp, minimize, LinearConstraint, Bounds
from scipy.sparse import lil_matrix, csr_matrix
av=sys.argv; sys.argv=[av[0]]
from mesh_family import net, E as Emin, U
V=U/math.sqrt(3); Vg=np.array([[0,0],[1,0],[.5,math.sqrt(3)/2]]); S3=list(itertools.permutations(range(3)))
if av[1]=='grid':
    z=np.load(av[2]); k=z['w']>1e-7; us=sorted(set(z['I'][k].ravel())); Q=np.linalg.inv(np.c_[Vg,np.ones(3)].T)
    B=np.c_[z['X'][us],np.ones(len(us))]@Q.T; R,near=int(av[3]),int(av[4]); tag='grid'+av[2].split('_')[-1][:-4]
else:
    n,M,R,near=map(int,av[2:6]); _,X=Emin(n,.5); Q=np.linalg.inv(np.c_[V,np.ones(3)].T); B=np.c_[X,np.ones(len(X))]@Q.T
    G=np.array([(i,j,M-i-j) for i in range(M+1) for j in range(M+1-i)])/M; d=np.linalg.norm((G@V)[:,None]-(B@V)[None],axis=2).min(1); B=np.r_[B,G[d>.35/M]]; tag=f'mesh{n}_{M}'
B=np.array([b for b in B if b.max()<1-1e-6]); B=np.r_[[b[list(s)] for b in B for s in S3]]
keep=[]
for b in B:
    if all(np.abs(b-c).max()>1e-5 for c in keep): keep.append(b)
B=np.r_[np.array(keep),np.eye(3)]; n0=len(B); NP=n0-3; Tm=[NP,NP+1,NP+2]; X=B@V
perm=[(np.array([int(np.argmin(np.abs(B-b[list(s)]).max(1))) for b in B]),s) for s in S3]
for g,_ in perm: assert len(set(g))==n0
def geo(X,w,I):
    k=w>1e-9; w,I=w[k],I[k]
    def f(y,ep=1e-9):
        Z=X.copy(); Z[:NP]=y.reshape(-1,2); D=Z[I[:,0]]-Z[I[:,1]]; r=np.sqrt((D**2).sum(1)+ep**2); G=np.zeros_like(Z)
        np.add.at(G,I[:,0],(w/r)[:,None]*D); np.add.at(G,I[:,1],-(w/r)[:,None]*D); return w@r,G[:NP].ravel()
    z=minimize(f,X[:NP].ravel(),jac=True,method='L-BFGS-B',options=dict(maxiter=30000,maxfun=60000,ftol=1e-15,gtol=1e-11)); Y=X.copy(); Y[:NP]=z.x.reshape(-1,2); return z.fun,Y
def cut(w,I):
    m0=len(I); k=w>1e-10; w,I=w[k],I[k]; m=len(I); A=lil_matrix((6*m+n0,3*n0+m)); lo=np.zeros(6*m+n0); hi=np.full(6*m+n0,np.inf); r=0
    for e,(u,v) in enumerate(I):
        for q in range(3):
            for s in (1,-1): A[r,3*n0+e]=1; A[r,3*u+q]=-s; A[r,3*v+q]=s; r+=1
    for v in range(n0): A[r,3*v:3*v+3]=1; lo[r]=hi[r]=1; r+=1
    lb=np.zeros(3*n0+m)
    for q,t in enumerate(Tm): lb[3*t+q]=1
    z=milp(np.r_[np.zeros(3*n0),w],constraints=LinearConstraint(csr_matrix(A),lo,hi),bounds=Bounds(lb,1),integrality=np.r_[np.ones(3*n0),np.zeros(m)],options=dict(mip_rel_gap=1e-7))
    return z.x[:3*n0].reshape(n0,3).argmax(1), z.mip_dual_bound
labs=[]; seen=set(); t0=time.time(); best=0
def add(l):
    k=0
    for g,s in perm:
        q=np.empty(n0,int)
        for v in range(n0): q[g[v]]=s.index(l[v]) if False else [i for i in range(3) if s[i]==l[v]][0]
        if any(q[Tm[i]]!=i for i in range(3)): continue
        if q.tobytes() not in seen: seen.add(q.tobytes()); labs.append(q); k+=1
    return k
for c in range(3): l=np.full(n0,c); l[NP:]=range(3); add(l)
add(np.argmax(B+1e-6*np.arange(3),1))
for rd in range(R):
    D=np.linalg.norm(X[:,None]-X[None],axis=2); S=set()
    for v in range(NP):
        for u in np.argsort(D[v])[1:near+1]: S.add(tuple(sorted((v,int(u)))))
        for t in Tm: S.add((v,t))
    S|={tuple(sorted((int(g[a]),int(g[b])))) for a,b in S for g,_ in perm}; I=np.array(sorted(S)); L=np.maximum(D[I[:,0],I[:,1]],1e-9); m=len(I); d={tuple(e):i for i,e in enumerate(I)}; pi=[np.array([d[tuple(sorted((int(g[a]),int(g[b]))))] for a,b in I]) for g,_ in perm]; ti=time.time()
    while 1:
        C=np.array([(l[I[:,0]]!=l[I[:,1]]) for l in labs]).T.astype(float); K=C.shape[1]
        r=linprog(np.r_[np.zeros(K),1],A_ub=np.c_[C,-L],b_ub=np.zeros(m),A_eq=np.r_[np.ones(K),0][None],b_eq=[1],bounds=[(0,None)]*K+[(None,None)],method='highs')
        w=np.maximum(-r.ineqlin.marginals,0); w/=w@L; w=sum(w[p] for p in pi)/6; l,val=cut(w,I)
        if val>r.fun-2e-6 or add(l)==0: break
    e,X2=geo(X,w,I); new=val/e
    print(rd,tag,'頂点',n0,'候補辺',m,'使った辺',int((w>1e-7).sum()),'切り方',K,'固定位置の値 %.6f'%r.fun,'T/E %.6f'%new,f'{time.time()-t0:.0f}s',flush=True)
    if new>best+1e-6: best=new; np.savez(f'results/alt_{tag}.npz',w=w,I=I,X=X2)
    elif rd>2: break
    X=X2
