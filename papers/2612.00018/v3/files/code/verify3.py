"""gap3.py の実例を別の定式化で検算する。重みを整数に丸め、3方カットを「頂点ごとに3択・辺ごとに切れたか1変数」の整数計画(gap3 とは別の式)で解く。
E は標準の置き方の費用で上から押さえ、さらに位置を動かして(凸最小化)実際の E も出す。L は3つの最小カットの和の半分。"""
import sys, math, json, numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds, minimize
from scipy.sparse import lil_matrix, csr_matrix
from scipy.sparse.csgraph import maximum_flow
z=np.load(sys.argv[1]); w,I,X=z['w'],z['I'],z['X']; S=10**6
W=np.rint(w*S).astype(int); k=W>0; W,I=W[k],I[k]; n=len(X); m=len(W)
V=np.array([[0,0],[1,0],[.5,math.sqrt(3)/2]]); T=[int(np.argmin(np.linalg.norm(X-v,axis=1))) for v in V]
ln=np.linalg.norm(X[I[:,0]]-X[I[:,1]],axis=1); cost=float(W@ln)
# z_e >= x_{u,k}-x_{v,k}、両向き。z は辺に1つ(gap3 は辺×3)
A=lil_matrix((6*m+n,3*n+m)); lo=np.zeros(6*m+n); hi=np.full(6*m+n,np.inf); r=0
for e,(u,v) in enumerate(I):
    for q in range(3):
        for s in (1,-1): A[r,3*n+e]=1; A[r,3*u+q]=-s; A[r,3*v+q]=s; r+=1
for v in range(n): A[r,3*v:3*v+3]=1; lo[r]=hi[r]=1; r+=1
lb=np.zeros(3*n+m); ub=np.ones(3*n+m)
for q,t in enumerate(T): lb[3*t+q]=1
res=milp(np.r_[np.zeros(3*n),W.astype(float)],constraints=LinearConstraint(csr_matrix(A),lo,hi),bounds=Bounds(lb,ub),integrality=np.r_[np.ones(3*n),np.zeros(m)],options=dict(mip_rel_gap=1e-6))
lab=res.x[:3*n].reshape(n,3).argmax(1); Tc=int(W[lab[I[:,0]]!=lab[I[:,1]]].sum())
def mc(t):
    M=lil_matrix((n+1,n+1),dtype=np.int32)
    for (u,v),c in zip(I,W): M[u,v]+=c; M[v,u]+=c
    for q in T:
        if q!=t: M[q,n]=2*10**8
    return maximum_flow(csr_matrix(M),t,n).flow_value
Lv=sum(mc(t) for t in T)/2
free=[i for i in range(n) if i not in T]
def f(y,ep=1e-7):
    Z=X.copy(); Z[free]=y.reshape(-1,2); D=Z[I[:,0]]-Z[I[:,1]]; r=np.sqrt((D**2).sum(1)+ep**2); G=np.zeros_like(Z)
    np.add.at(G,I[:,0],(W/r)[:,None]*D); np.add.at(G,I[:,1],-(W/r)[:,None]*D); return (W@r)/S, G[free].ravel()/S
opt=minimize(f,X[free].ravel(),jac=True,method='L-BFGS-B',options=dict(maxiter=20000,maxfun=40000)); E=min(opt.fun*S,cost)
print(f'{sys.argv[1].split("/")[-1]}: 頂点{len(set(I.ravel()))} 辺{m}  L={Lv/S:.6f} 置いた費用={cost/S:.6f} E≈{E/S:.6f} T={Tc/S:.6f} (整数計画の下界 {res.mip_dual_bound/S:.6f})')
print(f'  T/置いた費用 = {Tc/cost:.6f} (下界で {res.mip_dual_bound/cost:.6f})  E/L={E/Lv:.6f}  T/L={Tc/Lv:.6f}  2/sqrt3={2/math.sqrt(3):.6f}')
