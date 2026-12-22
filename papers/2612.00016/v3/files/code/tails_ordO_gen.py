"""順 d < d′ < τ の尾: [f_x, d) は x, x+1 の往復 k 回、d+1 = x−1、d+2 = x、[d+2, d′] は x+1 以下（x+2 は τ > d′ まで来ない）、
d′ は x+1 からの下り（d′+1 = x, d′+2 = x+1）で、x+3 への記録の up の最早の証人が（d′ より前の最後の x+1 の下り, d′] にある
（それより前の x+1 の時刻で部分和が等しいものが無い。後ろの和は自由）。
x の下り h が (d, τ) に要る（Lemma B）: 尾の中に無ければ d′ より後にあり、1 単位として足す。
tails(k, UMAX, v): v = P − 3k = 1 + Q″ の尾（f_x .. d′+2 の r 列）と、尾の外の h の有無を返す。"""
def tails(K, UMAX, VT, RMIN=3):
    out=[]
    pre=[0,1]*K
    def check(path):
        full=pre+[0,-1]+path+[0,1]
        D=len(pre); o=D+2; dp=len(full)-3
        if any(full[i]>=2 for i in range(0,dp+3)): return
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
        if 1+Qp==VT:
            # τ の窓: σ（x の時刻、σ ≤ d、[σ, d) は x と x+1）から τ まで Σ (u − x) = −1。d′+2 より後で和を下げるには
            # x からの下り（単位）が要る: 深さ D の谷は D 単位で高々 −D²。必要な単位の最小 = ⌈√(need)⌉
            import math
            sig=[i for i in range(0,D+1) if full[i]==0]
            need=min(sum(full[q] for q in range(sg,dp+3))+1 for sg in sig)
            extra=math.isqrt(need-1)+1 if need>0 else 0
            out.append((full, extra))
    def gen(path,nd,Q):
        if Q>VT+12 or len(path)>40: return
        if path[-1]==1 and len(path)>1: check(path)
        for st in (1,-1):
            r=path[-1]+st
            if r<-RMIN or r>1: continue
            nd2=nd+(1 if st==-1 and path[-1]<=0 else 0)
            if nd2>UMAX: continue
            gen(path+[r],nd2,Q+r+1)
    gen([0],0,1)
    return out
if __name__=='__main__':
    import sys
    K=int(sys.argv[1]); U=int(sys.argv[2])
    for v in range(4,20):
        ts=tails(K,U,v)
        if ts: print('v',v,'尾',len(ts),'x 以下の下りの最小(+外の h)',min(sum(1 for i in range(2*K+2,len(f)-3) if f[i]<=0 and f[i+1]==f[i]-1)+ext for f,ext in ts))
