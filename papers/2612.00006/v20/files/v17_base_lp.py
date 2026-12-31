"""基本の重みを Phal と同じ形 ω(m) = W_{β(m)}(⌊2n/m⌋)/m（段は鎖 1|2|6|30|210…）のまま、線形計画で選び直す。 # no-test: 探索用
変数 W_k(q) ≥ 0（k < NL、2 ≤ q ≤ Q）。行 (k, b)、2 ≤ b ≤ B: W_k(b) + Σ_{2≤u≤b/2} W_{min(k,β(u))}(⌊b/u⌋)/u ≥ 1。
一番深い段の極限 Λ_top = Σ_j α_j Σ_q W_j(q) log((q+1)/q) を 1+eps 以下に。
目的: X = Σ_{t≤B} (W_top(t) + A_top(t) − 1) log(1+1/t) を最大に（大きい素数の行の余り＝ブロックで回収できる量）。
使い方: python v17_base_lp.py Q B [NL=5] [eps=0] [K=2]   出力 base_lp_Q_B_NL_K.npz
一般の K: ω(m) = W_{β(m)}(⌊Kn/m⌋)/m（q ≥ K）。行 (k, b ≥ K): Σ_{1≤u≤b/K} W_{min(k,β(u))}(⌊b/u⌋)/u ≥ 1（u = 1 は段 k）。K = 2 が Phal の形で、K を倍にした形は元の形を含む。
"""
import sys, math, numpy as np, scipy.sparse as sp
from scipy.optimize import linprog
Q=int(sys.argv[1]); B=int(sys.argv[2]); NL=int(sys.argv[3]) if len(sys.argv)>3 else 5
eps=float(sys.argv[4]) if len(sys.argv)>4 else 0.0
K=int(sys.argv[5]) if len(sys.argv)>5 else 2
PR=[2,3,5,7,11,13][:NL-1]; top=NL-1
def beta(u):
    for i,p in enumerate(PR):
        if u%p==0: return i
    return top
BETA=[0]+[beta(u) for u in range(1,B+1)]
nv=NL*(Q-K+1); idx=lambda j,q:(j*(Q-K+1)+q-K)
rows=[];cols=[];vals=[]; r=0
obj=np.zeros(nv); const=0.0
for k in range(NL):
    for b in range(K,B+1):
        d={}
        if b<=Q: d[idx(k,b)]=1.0
        for u in range(2,b//K+1):
            q=b//u
            if q<=Q:
                i=idx(min(k,BETA[u]),q); d[i]=d.get(i,0)+1.0/u
        for i,v in d.items(): rows.append(r);cols.append(i);vals.append(v)
        if k==top:
            w=math.log(1+1/b)
            for i,v in d.items(): obj[i]+=w*v
            const-=w
        r+=1
A=sp.csr_matrix((vals,(rows,cols)),shape=(r,nv))
# 密度 α_j^{(k)}: min(k,β(u)) = j となる u の密度
def dens(k):
    a=[];rem=1.0
    for j in range(k):
        a.append(rem/PR[j]); rem*=1-1/PR[j]
    a.append(rem); return a
lam=np.zeros((NL,nv))
for k in range(NL):
    for j,a in enumerate(dens(k)):
        for q in range(K,Q+1): lam[k,idx(j,q)]=a*math.log((q+1)/q)
Aub=sp.vstack([-A, sp.csr_matrix(lam[top:top+1]), sp.csr_matrix(-lam)])
bub=np.concatenate([-np.ones(r),[1+eps],-np.ones(NL)])
res=linprog(-obj,A_ub=Aub,b_ub=bub,bounds=(0,None),method='highs-ipm')
W=res.x.reshape(NL,Q-K+1)
print("status",res.status,"X =",-res.fun+const)
print("Λ_k =",lam@res.x)
# 位置の項 Z = Σ_j α_j Σ_q W_j(q)·∫_{2/(q+1)}^{2/q} log(1/x) dx/x
f=lambda q:(math.log((q+1)/K)**2-math.log(q/K)**2)/2
Z=sum(a*W[j,q-K]*f(q) for j,a in enumerate(dens(top)) for q in range(K,Q+1))
print("Z =",Z,"  γ−Z−X =",0.5772156649-Z-(-res.fun+const))
for k in range(NL): print(k,[round(float(x),3) for x in W[k,:12]], "supp≤",int(np.nonzero(W[k]>1e-7)[0].max())+K if (W[k]>1e-7).any() else None)
np.savez(f"base_lp_{Q}_{B}_{NL}_{K}.npz",W=W)
