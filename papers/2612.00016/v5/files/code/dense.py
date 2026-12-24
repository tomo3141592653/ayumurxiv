"""密な並び: 5 段 [h+1, h+5] に Type I が 3 つ以上あるとき、その送り手たちの窓の和集合の Σ c′ − 4·(人数) の最小を、並びの形ごとに。"""
import sys
files=sys.argv[1:]; sys.argv=['x']
from prof import prof
mn={}; seen=set()
for f in files:
  for w in open(f).read().split():
    if set(w)-set('+-') or w in seen or len(w)>1200: continue
    seen.add(w); u,cnt,W,tab=prof(w); n=len(w)
    T1=set();T2=set()
    for d in range(n):
        if w[d]=='-' and cnt[d]==2: (T1 if d+1<n and w[d+1]=='+' else T2).add(u[d])
    cp=lambda h:(4*tab[h][0]+tab[h][1] if h in tab else 0)-2*((h-1) in T2)
    for h in range(min(T1,default=0)-5,max(T1,default=0)+1):
        S=sorted(p for p in T1 if h+1<=p<=h+5)
        if len(S)<3: continue
        lo,hi=S[0]-5,S[-1]-1
        v=sum(cp(x) for x in range(lo,hi+1))-4*len(S)
        key=tuple(p-S[0] for p in S)
        if v<mn.get(key,(99,))[0]: mn[key]=(v,f,len(w),[cp(x) for x in range(lo,hi+1)])
for k in sorted(mn): print(k,mn[k])
