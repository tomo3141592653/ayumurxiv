"""f_x から先の尾（x 基準の高さ、f_x で 0、m(x) = 1 なので x からの下りは d だけ、d の次は −1、その後は ≥ 0）を並べ、
d が B で払われる（τ = x+2 への記録の up の窓で最初の x の下り）、d′（x+1 からの下りで Type I、x+3 への記録の up で B）
が成り立つものについて、k（d より前の x と x+1 の往復の数）と P = Σ_{[f_x, d′]} (u − L1)（W′ の正の部分のうち f_x 以降）を集める。"""
import sys, itertools, collections
MAXLEN=int(sys.argv[1]) if len(sys.argv)>1 else 22
res=collections.defaultdict(set); ex={}
def check(t):
    # t: 高さ列（x 基準）。t[0]=0 (f_x)
    n=len(t)
    downs=[i for i in range(n-1) if t[i+1]==t[i]-1]
    xd=[i for i in downs if t[i]==0]
    if len(xd)!=1: return
    d=xd[0]
    if t[d+1]!=-1 or d+2>=n or t[d+2]!=0: return
    # τ: 最初に +2 へ上がる上り（時刻 τ は +1 にいる）
    tau=next((i for i in range(n-1) if t[i]==1 and t[i+1]==2),None)
    if tau is None or tau<d: return
    # τ の窓: σ（高さ 0、σ ≥ 0）で Σ_{[σ,τ)} t = −1 のうち最小、その後の最初の x の下りが d
    sig=[s for s in range(tau) if t[s]==0 and sum(t[q] for q in range(s,tau))==-1]
    if not sig or next((i for i in xd if i>=min(sig)),None)!=d: return
    # d′: x+1 からの下りで Type I（次が上り）、x+3 への記録の up の窓で B（最初の x+1 の下り）
    tau3=next((i for i in range(n-1) if t[i]==2 and t[i+1]==3),None)
    if tau3 is None: return
    sig3=[s for s in range(tau3) if t[s]==1 and sum(t[q]-1 for q in range(s,tau3))==-1]
    if not sig3: return
    x1d=[i for i in downs if t[i]==1]
    dp=next((i for i in x1d if i>=min(sig3)),None)
    if dp is None or dp+2>=n or t[dp+2]!=1: return
    if dp < tau: return   # 主順序 d < τ < d′
    k=sum(1 for i in range(d) if t[i]==1)
    P=sum(t[q]+1 for q in range(0,dp+1))   # u − L1 = t + 1
    res[k].add(P)
    if (k,P) not in ex or len(t)<len(ex[(k,P)]): ex[(k,P)]=list(t)
def gen(t):
    if len(t)>MAXLEN: return
    check(t)
    if t[-1]>=4: return
    for s in (1,-1):
        v=t[-1]+s
        if v<-1: continue
        if v==-1 and (t[-1]!=0): continue
        gen(t+[v])
gen([0])
for k in sorted(res): print("k",k,"P (= A′ − 1 − (W の正の部分 = 0)) の値", sorted(res[k])[:20])
for k in sorted(res):
    for P in sorted(res[k])[:3]: print("例 k",k,"P",P," ".join(map(str,ex[(k,P)])))
