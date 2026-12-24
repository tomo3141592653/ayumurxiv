"""K 一般の貪欲な重み（Phal の規則の K 版）を浮動小数で作って様子を見る。 # no-test: 探索用
W_k(b) = max(0, 1 − A_k(b)) + extra_k(b)、A_k(b) = Σ_{2≤u≤b/K} W_{min(k,β(u))}(⌊b/u⌋)/u。
使い方: python v18_k_greedy.py K B [extra 指定 'k:q:v,...'] [lim 'l0,l1,l2,l3,l4']
"""
import sys, math, numpy as np
K=int(sys.argv[1]); B=int(sys.argv[2])
extra={}
if len(sys.argv)>3 and sys.argv[3]!='-':
    for s in sys.argv[3].split(','):
        k,q,v=s.split(':'); extra[(int(k),int(q))]=eval(v)
lims=[int(x) for x in sys.argv[4].split(',')] if len(sys.argv)>4 and sys.argv[4]!='-' else [B]*5
HEAD=np.load(sys.argv[5])['W'] if len(sys.argv)>5 else None
PR=[2,3,5,7]; NL=5; top=4
u=np.arange(B+1)
beta=np.full(B+1,top)
for i in reversed(range(4)): beta[u%PR[i]==0]=i
W=np.zeros((NL,B+2)); A=np.zeros((NL,B+2))
def dens(k):
    a=[];rem=1.0
    for j in range(k): a.append(rem/PR[j]); rem*=1-1/PR[j]
    a.append(rem); return a
M=K
while M<=B:
    hi=min(2*M,B+1)   # ブロック [M,hi)
    delta=np.zeros((NL,hi-M))
    # D_j(q) = W_j(q) − W_j(q−1), q < M が決まっている。b = q·u ∈ [M,hi), u ≥ 2
    D=W[:,1:M+1]-W[:,0:M]   # D[:,q-1]
    nzq=np.nonzero(np.abs(D).sum(0)>0)[0]+1
    for q in nzq:
        if q<K: continue
        u0=max(2,-(-M//q)); u1=(hi-1)//q
        if u1<u0: continue
        us=np.arange(u0,u1+1); bs=us*q-M; bu=beta[us]
        for k in range(NL):
            j=np.minimum(k,bu)
            np.add.at(delta[k],bs,D[j,q-1]/us)
    for k in range(NL):
        a=A[k,M-1]+np.cumsum(delta[k]); A[k,M:hi]=a
        bb=np.arange(M,hi)
        w=np.maximum(0,1-a); w[bb>lims[k]]=0
        if HEAD is not None:
            hq=np.zeros(hi-M); n=HEAD.shape[1]; lo=M-K
            if lo<n: seg=HEAD[k,lo:min(n,hi-K)]; hq[:len(seg)]=seg
            w=np.maximum(w,hq)
        W[k,M:hi]=w
        for (kk,q),v in extra.items():
            if kk==k and M<=q<hi: W[k,q]+=v
    M=hi
q=np.arange(K,B+1); lg=np.log((q+1)/q)
H=[(W[j,K:B+1]*lg).sum() for j in range(NL)]
for k in range(NL):
    lam=sum(a*H[j] for j,a in enumerate(dens(k)))
    nz=np.nonzero(W[k,:B+1]>1e-12)[0]
    row=W[k,K:B+1]+A[k,K:B+1]
    print(f"level {k}: Λ={lam:.8f} last nonzero {nz.max() if len(nz) else None} count {len(nz)} min row tail(B/2..B)={row[len(row)//2:].min():.8f} sum(q+1)W={(W[k,K:B+1]*(q+1)).sum():.1f}")
row=W[top,K:B+1]+A[top,K:B+1]
X=((row-1)*lg).sum()
lamt=sum(a*H[j] for j,a in enumerate(dens(top)))
f=(np.log((q+1)/K)**2-np.log(q/K)**2)/2
Hp=[-(W[j,K:B+1]*f).sum() for j in range(NL)]
# A'(0) = Σ d_i'(0) H_i(0) + d_i(0) H_i'(0)
def dprime():
    # d_i(z) = Π_{l<i}(1−p_l^{−s}) p_i^{−s} (i<4), d_4 = Π(1−p^{−s}); derivative at z=0
    out=[]
    for i in range(5):
        val=1.0; der=0.0
        for l in range(min(i,4)):
            p=PR[l]; val*= (1-1/p); der+= (math.log(p)/p)/(1-1/p)
        if i<4:
            p=PR[i]; val/=p; der+= -math.log(p)
        out.append(val*der)
    return out
dp=dprime(); al=dens(top)
Ap=sum(dp[i]*H[i]+al[i]*Hp[i] for i in range(NL))
print(f"K={K} B={B}  Λ_top−1={lamt-1:.3e}  X(sum to B)={X:.6f}  γ+A'(0)={0.5772156649+Ap:.6f}  first rows top:",np.round(row[:16],4))
print(f"c′ 見込み(cost 26.75) = {0.5772156649+Ap-0.0075652-26.75*(lamt-1):.6f}")
TV=[sum(abs(W[j,q]-W[j,q-1])*q for q in range(K,B+1)) for j in range(NL)]
print("Σq|ΔW| per level:",np.round(TV,1))
print("W_top first:",np.round(W[top,K:K+20],4))
np.savez(f"/tmp/claude-1000/s/658238580542/scratchpad/kg_{K}_{B}.npz",W=W,A=A)
