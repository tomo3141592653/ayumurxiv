"""(I1) の残りの場合の実例: [p−6,p−2] に Type II がない Type I p で、(a) p−1 が Type II、(b) (c(p−2),c(p−1)) ∈ {(1,1),(2,0),(2,1),(1,2),(3,0)}。Σ_{p−5}^{p−3} c の最小と例。"""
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
    c=lambda h:(4*tab[h][0]+tab[h][1] if h in tab else 0)
    for p in T1:
        if any(p-6<=x<=p-2 for x in T2): continue
        k=('p−1 が Type II' if p-1 in T2 else 'p−1 は II でない', c(p-2), c(p-1))
        if c(p-2)+c(p-1)>=4: continue
        v=sum(c(h) for h in range(p-5,p-2))
        if v<mn.get(k,(99,))[0]: mn[k]=(v,f,len(w),[c(h) for h in range(p-5,p+1)],[tuple(tab[h]) if h in tab else (0,0,0) for h in range(p-5,p+1)])
for k in sorted(mn): print(k,mn[k])
