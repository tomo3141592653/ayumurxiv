"""正三角形(辺1)の格子上で、3方カット T とユークリッド緩和 E の比の上限を列生成で求める。
主問題: 頂点を端に割り当てる分割の混合 λ で、全ての辺 e について P(e が切れる) <= c*|e| となる最小の c。
双対: 重み w>=0, Σ w|e|=1 のもとで最小3方カットの最大。双対の w は T(w)>=c かつ E(w)<=1 の実例になる(下界)。
使い方: gap3.py N [euclid|l1] [族の細かさ M]  (N は一辺の分割数、3の倍数なら重心が格子点)"""
import sys, math, itertools, time
import numpy as np
from scipy.optimize import linprog, milp, LinearConstraint, Bounds
from scipy.sparse import lil_matrix, csr_matrix
N=int(sys.argv[1]); norm=sys.argv[2] if len(sys.argv)>2 else 'euclid'
P=[(i,j,N-i-j) for i in range(N+1) for j in range(N+1-i)]; ix={p:t for t,p in enumerate(P)}; n=len(P)
V=np.array([[0,0],[1,0],[.5,math.sqrt(3)/2]]); X=np.array(P)/N@V
R=3 if N>=6 else 2
D=[(a,b,-a-b) for a in range(-R,R+1) for b in range(-R,R+1) if (a,b)>(0,0) and math.gcd(a,b)==1 and max(abs(a),abs(b),abs(a+b))<=R]
E=[(ix[p],ix[q]) for p in P for d in D for q in [tuple(x+y for x,y in zip(p,d))] if q in ix]
if N%3==0:
    c0=ix[(N//3,)*3]
    for t in [(N,0,0),(0,N,0),(0,0,N)]: E.append((c0,ix[t]))
m=len(E); I=np.array(E)
if norm=='euclid': L=np.linalg.norm(X[I[:,0]]-X[I[:,1]],axis=1)
else: L=np.abs(np.array(P)[I[:,0]]-np.array(P)[I[:,1]]).sum(1)/2/N
T=[ix[(N,0,0)],ix[(0,N,0)],ix[(0,0,N)]]
# 価格付け: 最小3方カット。変数 x[v,k]∈{0,1}, z[e,k]>=|x_u,k - x_v,k|, 費用 w_e*Σ_k z/2
nv=3*n+3*m; A=lil_matrix((6*m+n,nv)); lo=np.zeros(6*m+n); hi=np.full(6*m+n,np.inf); r=0
for e,(u,v) in enumerate(E):
    for k in range(3):
        for s in (1,-1):
            A[r,3*n+3*e+k]=1; A[r,3*u+k]=s; A[r,3*v+k]=-s; r+=1
for v in range(n):
    for k in range(3): A[r,3*v+k]=1
    lo[r]=hi[r]=1; r+=1
A=csr_matrix(A); lb=np.zeros(nv); ub=np.ones(nv)
for k,t in enumerate(T): lb[3*t+k]=1
integ=np.r_[np.ones(3*n),np.zeros(3*m)]
def mincut(w):
    res=milp(np.r_[np.zeros(3*n),np.repeat(w/2,3)],constraints=LinearConstraint(A,lo,hi),bounds=Bounds(lb,ub),integrality=integ,options=dict(mip_rel_gap=1e-7))
    lab=res.x[:3*n].reshape(n,3).argmax(1); return lab
def perms(lab):
    """S3 で動かした6枚"""
    out=[]
    for s in itertools.permutations(range(3)):
        q=np.empty(n,int)
        for v,p in enumerate(P):
            pp=tuple(p[s[i]] for i in range(3)); q[ix[pp]]=s.index(lab[v])
        out.append(q)
    return out
cols=[]; seen=set()
def add(lab):
    k=0
    for q in perms(lab):
        assert all(q[T[i]]==i for i in range(3))
        b=q.tobytes()
        if b not in seen: seen.add(b); cols.append((q[I[:,0]]!=q[I[:,1]]).astype(float)); k+=1
    return k
add(np.array(P).argmax(1)); best=0; t0=time.time()
def seed(M):
    """Y・CC・T の族(families.py と同じ)を最初の列に入れる"""
    v=np.array([[0,1],[-math.sqrt(3)/2,-.5],[math.sqrt(3)/2,-.5]])/math.sqrt(3); Z=np.array(P)/N@v
    h=[(Z-v[i])@(-v[i]*math.sqrt(3)) for i in range(3)]; g=(np.arange(M)+.5)/M; H=math.sqrt(3)/2; eps=1.3e-6
    def put(q):
        if all(q[T[i]]==i for i in range(3)): add(q)
    for x in g:
        for y in g:
            put(((Z-(x+eps)*v[1]-(y+2.1*eps)*v[2])@v.T).argmax(1))
            a,b=x*H+eps,y*H+eps
            if (a+b)*2/math.sqrt(3)<=1+1e-4: q=np.full(n,2); q[h[0]<a]=0; q[h[1]<b]=1; put(q)
            q=np.where((Z-v[1])@(v[2]-v[1])<y+eps,1,2); q[h[0]<a]=0; put(q)
if len(sys.argv)>3: seed(int(sys.argv[3])); print('seed',len(cols),flush=True)
for it in range(400):
    C=np.array(cols).T; K=C.shape[1]
    res=linprog(np.r_[np.zeros(K),1],A_ub=np.c_[C,-L],b_ub=np.zeros(m),A_eq=np.r_[np.ones(K),0][None],b_eq=[1],bounds=[(0,None)]*K+[(None,None)],method='highs')
    ubv=res.fun; w=np.maximum(-res.ineqlin.marginals,0); w/=w@L
    lab=mincut(w); val=w@(lab[I[:,0]]!=lab[I[:,1]]); best=max(best,val)
    if it%10==0 or N>=15: print(it,K,round(best,6),round(ubv,6),f'{time.time()-t0:.0f}s',flush=True)
    if ubv-best<1e-5 or add(lab)==0: break
print('RESULT',norm,'N',N,'iter',it,'edges',m,'lower',best,'upper(grid)',ubv,'2/sqrt3',2/math.sqrt(3),f'{time.time()-t0:.0f}s')
np.savez(f'/tmp/claude-1000/s/518594284863/scratchpad/holo/gap_{norm}_{N}.npz',w=w,I=I,X=X,L=L)
