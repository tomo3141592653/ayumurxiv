"""K の形の基本の重みの表（台 K ≤ q ≤ Q、有限）を、切除平面つきの線形計画で選ぶ。 # no-test: 探索用
行 (k,b) ≥ 1+sl を b ≤ B0 の全部と、b ≤ Bbig で破れた行（毎回足す）に課す。尾の貪欲な継ぎ足しはしない。
変数 W_j(q) ≥ 0 と e = Λ_top − 1。クッション: K ≤ q < 4K で W_4(q) ≥ kappa·e、行_4(q) ≥ 1 + kappa·e。
目的: A′(0) − cost·e − tv·Σ q|ΔW_4(q)|。
使い方: python v18_k_cut.py K Q B0 Bbig emin [kappa=140] [cost=26.75] [mu=0.003] [tv=0] [rounds=25]
出力: scratchpad/kcut_K_Q_emin.npz
"""
import sys, math, numpy as np, scipy.sparse as sp
from scipy.optimize import linprog
a=sys.argv; K=int(a[1]); Q=int(a[2]); B0=int(a[3]); Bbig=int(float(a[4])); emin=float(a[5])
kappa=float(a[6]) if len(a)>6 else 140.0; cost=float(a[7]) if len(a)>7 else 26.75
mu=float(a[8]) if len(a)>8 else 0.003; tv=float(a[9]) if len(a)>9 else 0.0; rounds=int(a[10]) if len(a)>10 else 25
sl=1e-7
PR=[2,3,5,7]; NL=5; top=4
U=Bbig//K+2
uu=np.arange(U+1); beta=np.full(U+1,top,dtype=np.int8)
for i in reversed(range(4)): beta[uu%PR[i]==0]=i
inv=np.zeros(U+1); inv[1:]=1.0/uu[1:]
P=np.zeros((NL,U+1))
for j in range(NL): P[j]=np.cumsum(np.where(beta==j,inv,0.0))
PG=np.cumsum(P[::-1],axis=0)[::-1]   # PG[k] = Σ_{j≥k} P_j
n1=Q-K+1; nW=NL*n1; E=nW; nT=(n1+1) if tv>0 else 0; nv=nW+1+nT
def rowcoef(k,b):
    qs=np.arange(K,min(Q,b)+1); hi=b//qs; lo=b//(qs+1)
    cols=[];vals=[]
    for j in range(k+1):
        T=P[j] if j<k else PG[k]
        c=T[hi]-T[lo]; nz=c!=0
        cols.append(j*n1+qs[nz]-K); vals.append(c[nz])
    return np.concatenate(cols),np.concatenate(vals)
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
qv=np.arange(K,Q+1); lg=np.log((qv+1)/qv); ff=(np.log((qv+1)/K)**2-np.log(qv/K)**2)/2
lam=np.zeros((NL,nW))
for k in range(NL):
    for j,al in enumerate(dens(k)): lam[k,j*n1:(j+1)*n1]=al*lg
dp=dprime(); alt=dens(top); obj=np.zeros(nv)
for j in range(NL): obj[j*n1:(j+1)*n1]=dp[j]*lg-alt[j]*ff
R=[];C=[];V=[];rhs=[]
def add(cols,vals,b0):
    r=len(rhs); R.append(np.full(len(cols),r)); C.append(np.asarray(cols)); V.append(np.asarray(vals,float)); rhs.append(b0)
def addrow(k,b):
    c,v=rowcoef(k,b)
    if k==top and b<4*K: c=np.append(c,E); v=np.append(-v,kappa); add(c,v,-1.0-sl)
    else: add(c,-v,-1.0-sl)
for k in range(NL):
    for b in range(K,B0+1): addrow(k,b)
for k in range(top): add(np.arange(nW),-lam[k],-(1+mu))
for q in range(K,4*K): add([top*n1+q-K,E],[-1.0,kappa],0.0)
if tv>0:
    T0=nW+1
    for q in range(K,Q+2):
        t=T0+q-K; cols=[t];vals=[-1.0]
        if q<=Q: cols.append(top*n1+q-K); vals.append(float(q))
        if q>K: cols.append(top*n1+q-K-1); vals.append(-float(q))
        add(cols,vals,0.0); add(cols,[-1.0]+[-x for x in vals[1:]],0.0)
c=-obj.copy(); c[E]=cost
if tv>0: c[nW+1:]=tv
bnds=[(0,None)]*nW+[(emin,None)]+[(0,None)]*nT
Aeq=sp.csr_matrix((np.concatenate([lam[top],[-1.0]]),(np.zeros(nW+1,int),np.arange(nW+1))),shape=(1,nv))
def allrows(W,k,Bm):
    """行 (k,b) を b ≤ Bm の全部で（差分のふるい、浮動小数）"""
    d=np.zeros(Bm+1)
    Wp=np.zeros((NL,Q+3)); Wp[:,K:Q+1]=W
    for q in range(K,Q+2):
        D=Wp[:,q]-Wp[:,q-1]
        if not D.any(): continue
        us=np.arange(1,Bm//q+1); j=np.minimum(k,beta[us])
        d[us*q]+=D[j]/us
    return np.cumsum(d)
seen=set()
for it in range(rounds):
    Aub=sp.csr_matrix((np.concatenate(V),(np.concatenate(R),np.concatenate(C))),shape=(len(rhs),nv))
    res=linprog(c,A_ub=Aub,b_ub=np.array(rhs),A_eq=Aeq,b_eq=[1.0],bounds=bnds,method='highs')
    if res.status!=0: print("LP status",res.status,res.message); break
    x=res.x; W=x[:nW].reshape(NL,n1); e=x[E]; Ap=float(obj[:nW]@x[:nW])
    TVt=sum(q*abs((W[top,q-K] if q<=Q else 0)-(W[top,q-K-1] if q>K else 0)) for q in range(K,Q+2))
    nbad=0; worst=0
    for k in range(NL):
        row=allrows(W,k,Bbig); bs=np.nonzero(row[B0+1:]<1.0)[0]+B0+1
        if len(bs)==0: continue
        nbad+=len(bs); viol=1-row[bs]; worst=max(worst,viol.max())
        pick=set(bs[np.argsort(-viol)[:300]].tolist())|set(bs[np.argsort(-viol*bs)[:300]].tolist())|set(bs[:100].tolist())
        for b in pick:
            if (k,b) not in seen: seen.add((k,b)); addrow(k,int(b))
    print(f"round {it}: e={e:.3e} γ+A'={0.5772156649+Ap:.6f} c'={0.5772156649+Ap-0.0075652-cost*e:.6f} TVtop={TVt:.1f} bad rows={nbad} worst={worst:.2e} cuts={len(seen)}",flush=True)
    np.savez(f"/tmp/claude-1000/s/658238580542/scratchpad/kcut_{K}_{Q}_{emin}.npz",W=W,K=K,e=e,done=(nbad==0),Bbig=Bbig)
    if nbad==0: break
print("Λ_k−1 =",lam@x[:nW]-1)
for k in range(NL): print(k,[round(float(v),4) for v in W[k,:16]],"supp≤",int(np.nonzero(W[k]>1e-9)[0].max())+K)
