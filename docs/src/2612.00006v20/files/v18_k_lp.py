"""K の形の基本の重みの頭を線形計画で選ぶ（クッション (R2) と ε₀ の費用つき）。 # no-test: 探索用
変数 W_j(q) ≥ 0（j < 5、K ≤ q ≤ Q）と e = Λ_top − 1。
 行 (k,b) ≥ 1（K ≤ b ≤ B）、Λ_k ≥ 1 + mu（k < 4）、e ≥ emin、
 クッション: K ≤ q < 4K で W_4(q) ≥ kappa·e、行_4(q) ≥ 1 + kappa·e。
 目的: A′(0) − cost·e を最大に（c′ = γ + A′(0) − 0.0075652 − cost·ε₀ の見込み）。
使い方: python v18_k_lp.py K Q B [mu=0.003] [emin=1e-4] [kappa=140] [cost=26.75] [tv=0]
 tv > 0 なら Σ_j Σ_q q|ΔW_j(q)| に重み tv の罰を付ける（表の全変動を小さく保つ）。
"""
import sys, math, numpy as np, scipy.sparse as sp
from scipy.optimize import linprog
a=sys.argv; K=int(a[1]); Q=int(a[2]); B=int(a[3])
mu=float(a[4]) if len(a)>4 else 0.003; emin=float(a[5]) if len(a)>5 else 1e-4
kappa=float(a[6]) if len(a)>6 else 140.0; cost=float(a[7]) if len(a)>7 else 26.75
tv=float(a[8]) if len(a)>8 else 0.0
c4=float(a[9]) if len(a)>9 else 0.0   # >0 ならクッションを e と切り離して固定値にする
PR=[2,3,5,7]; NL=5; top=4
def beta(u):
    for i,p in enumerate(PR):
        if u%p==0: return i
    return top
BETA=[0]+[beta(u) for u in range(1,B+1)]
n1=Q-K+1; nW=NL*n1; idx=lambda j,q:(j*n1+q-K); E=nW
nv=nW+1+(NL*(n1+1) if tv>0 else 0)
def dens(k):
    al=[];rem=1.0
    for j in range(k): al.append(rem/PR[j]); rem*=1-1/PR[j]
    al.append(rem); return al
def dprime():
    out=[]
    for i in range(5):
        val=1.0; der=0.0
        for l in range(min(i,4)):
            p=PR[l]; val*=(1-1/p); der+=math.log(p)/(p-1)
        if i<4: p=PR[i]; val/=p; der-=math.log(p)
        out.append(val*der)
    return out
rows=[];cols=[];vals=[];rhs=[]; r=0
def add(d,b0):
    global r
    for i,v in d.items(): rows.append(r);cols.append(i);vals.append(v)
    rhs.append(b0); r+=1
# 行 ≥ 1 を −行 ≤ −1 の形で
for k in range(NL):
    for b in range(K,B+1):
        d={}
        for u in range(1,b//K+1):
            q=b//u
            if q<=Q:
                i=idx(min(k,BETA[u]),q); d[i]=d.get(i,0)-1.0/u
        if k==top and b<4*K and c4==0: d[E]=kappa
        add(d,-1.0-(c4 if (k==top and b<4*K) else 0.0))
lam=np.zeros((NL,nW))
for k in range(NL):
    for j,al in enumerate(dens(k)):
        for q in range(K,Q+1): lam[k,idx(j,q)]=al*math.log((q+1)/q)
for k in range(top):
    add({i:-lam[k,i] for i in range(nW) if lam[k,i]},-(1+mu))
for q in range(K,4*K):
    if c4>0: add({idx(top,q):-1.0},-c4)
    else: add({idx(top,q):-1.0,E:kappa},0.0)
if tv>0:
    T0=nW+1
    for j in range(NL):
        for q in range(K,Q+2):
            t=T0+j*(n1+1)+q-K
            d={t:-1.0}
            if q<=Q: d[idx(j,q)]=float(q)
            if q>K: d[idx(j,q-1)]=d.get(idx(j,q-1),0)-float(q)
            add(dict(d),0.0); d2={i:(-v if i!=t else v) for i,v in d.items()}; add(d2,0.0)
Aub=sp.csr_matrix((vals,(rows,cols)),shape=(r,nv))
Aeq=sp.csr_matrix((np.concatenate([lam[top],[-1.0]]),(np.zeros(nW+1,int),np.arange(nW+1))),shape=(1,nv))
dp=dprime(); al=dens(top)
obj=np.zeros(nv)
for j in range(NL):
    for q in range(K,Q+1):
        obj[idx(j,q)]=dp[j]*math.log((q+1)/q)-al[j]*(math.log((q+1)/K)**2-math.log(q/K)**2)/2
c=-obj.copy(); c[E]=cost
if tv>0: c[nW+1:]=tv
bnds=[(0,None)]*nW+[(emin,None)]+[(0,None)]*(nv-nW-1)
res=linprog(c,A_ub=Aub,b_ub=np.array(rhs),A_eq=Aeq,b_eq=[1.0],bounds=bnds,method='highs-ipm')
x=res.x; W=x[:nW].reshape(NL,n1); e=x[E]
Ap=float(obj@x)
print("status",res.status,"e =",e,"A'(0) =",Ap,"γ+A' =",0.5772156649+Ap,"  c' 見込み =",0.5772156649+Ap-0.0075652-cost*e)
print("Λ_k−1 =",lam@x[:nW]-1)
TVq=sum(q*abs((W[j,q-K] if q<=Q else 0)-(W[j,q-K-1] if q>K else 0)) for j in range(NL) for q in range(K,Q+2))
print("Σ q|ΔW| =",TVq)
for k in range(NL): print(k,[round(float(v),3) for v in W[k,:16]],"supp≤",int(np.nonzero(W[k]>1e-7)[0].max())+K)
np.savez(f"/tmp/claude-1000/s/658238580542/scratchpad/klp_{K}_{Q}_{B}_{c4}.npz",W=W,K=K,e=e)
