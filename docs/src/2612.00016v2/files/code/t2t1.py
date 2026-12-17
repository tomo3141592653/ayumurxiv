"""q ∈ T₂ と q+1 ∈ T₁ が並ぶ形: c(q+1) の分布、c′(q+1) = 0 の頻度、c(q−1..q+1) の最小。"""
import sys, glob, collections
sys.argv=['x']
from prof import prof
seen=set(); dist=collections.Counter(); mn=(99,)
for f in glob.glob('*.txt'):
  for w in open(f).read().split():
    if set(w)-set('+-') or w in seen or len(w)>1200: continue
    seen.add(w); u,cnt,W,tab=prof(w); n=len(w)
    T1=set();T2=set()
    for d in range(n):
        if w[d]=='-' and cnt[d]==2: (T1 if d+1<n and w[d+1]=='+' else T2).add(u[d])
    c=lambda h:(4*tab[h][0]+tab[h][1] if h in tab else 0)
    for q in T2:
        if q+1 in T1:
            dist[min(c(q+1),9)]+=1
            v=c(q-1)+c(q)+c(q+1)
            if v<mn[0]: mn=(v,f,len(w),[c(h) for h in range(q-3,q+3)])
print('c(q+1) の分布',sorted(dist.items())); print('c(q−1)+c(q)+c(q+1) の最小',mn)
