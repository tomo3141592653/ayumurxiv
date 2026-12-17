"""I1 の強め（データ）: Type I の x（Type II なし [x−6, x−1]）で、d_x より前の高さ L1 = x−1 の時刻 w からの和
Σ_{[w, d_x)} (u − L1) の最小 S* と、d_x 以前の下りが [x−5, x−1] に払う単位 E。S* ごとの E の最小。"""
import glob, collections
from prof import prof
seen=set(); mn=collections.defaultdict(lambda:99); cnt_=collections.Counter()
for f in glob.glob('*.txt'):
  for w in open(f).read().split():
    if set(w)-set('+-') or w in seen or len(w)>1200: continue
    seen.add(w); u,cnt,W,tab=prof(w); n=len(w)
    T1={};T2=set()
    for d in range(n):
        if w[d]=='-' and cnt[d]==2:
            if d+1<n and w[d+1]=='+': T1[u[d]]=d
            else: T2.add(u[d])
    val=lambda d:4 if cnt[d]==0 else (1 if cnt[d]==1 else 0)
    downs=[d for d in range(n) if w[d]=='-']
    for x,dx in T1.items():
        if any(x-6<=q<=x-1 for q in T2): continue
        L1=x-1; acc=0; best=0
        for t in range(dx-1,-1,-1):
            acc+=u[t]-L1
            if u[t]==L1: best=min(best,acc)
        E=sum(val(d) for d in downs if d<=dx and x-5<=u[d]<=x-1)
        b=max(best,-12)
        mn[b]=min(mn[b],E); cnt_[b]+=1
for b in sorted(mn): print("S*",b,"件",cnt_[b],"E min",mn[b])
