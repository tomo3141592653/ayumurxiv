"""tails_aii.py の生成と条件を関数にしたもの: tails(k, UMAX, v) は v = P − 3k の尾（f_x .. d′+2 の r 列）を全部返す。"""
def tails(K, UMAX, VT, RMIN=3):
    out=[]
    pre=[0,1]*K
    def check(path):
        full=pre+[0,-1]+path+[0,1]
        D=len(pre); o=D+2; dp=len(full)-3
        tau=next((i for i in range(o,len(full)-1) if full[i]==1 and full[i+1]==2),None)
        if tau is None or tau>dp: return
        if not any(full[i]==0 and full[i+1]==-1 for i in range(o,dp)): return
        if any(full[i]>=3 for i in range(0,dp+1)): return
        if any(full[i]>=2 for i in range(0,tau+1)): return
        S=sum(full[i] for i in range(o,tau))
        if not (-K<=S<=0): return
        downs1=[i for i in range(dp) if full[i]==1 and full[i+1]==0]
        last=max([i for i in downs1 if i<dp],default=-1)
        ok=False
        for s in range(last+1,dp+1):
            if full[s]!=1: continue
            tot=sum(full[q]-1 for q in range(s,dp+2))
            if any(full[sp]==1 and sum(full[q]-1 for q in range(sp,dp+2))==tot for sp in range(0,s)): continue
            ok=True; break
        if not ok: return
        Qp=sum(full[i]+1 for i in range(o,dp+1))
        if 1+Qp==VT: out.append(full)
    def gen(path,nd,Q):
        if Q>VT+12 or len(path)>40: return
        if path[-1]==1 and len(path)>1: check(path)
        for st in (1,-1):
            r=path[-1]+st
            if r<-RMIN or r>2: continue
            nd2=nd+(1 if st==-1 and path[-1]<=0 else 0)
            if nd2>UMAX: continue
            gen(path+[r],nd2,Q+r+1)
    gen([0],0,1)
    return out
