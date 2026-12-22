"""Type I（高さ p）の部分窓 [p−i, p−j] の Σ c′ と Σ c の最小（全データ）。"""
import sys
files=sys.argv[1:]; sys.argv=['x']
from prof import prof
mn={}; mnc={}; seen=set()
for f in files:
  for w in open(f).read().split():
    if set(w)-set('+-') or w in seen or len(w)>1200: continue
    seen.add(w); u,cnt,W,tab=prof(w); n=len(w)
    T1=set();T2=set()
    for d in range(n):
        if w[d]=='-' and cnt[d]==2: (T1 if d+1<n and w[d+1]=='+' else T2).add(u[d])
    c=lambda h:(4*tab[h][0]+tab[h][1] if h in tab else 0)
    cp=lambda h:c(h)-2*((h-1) in T2)
    for p in T1:
      for i in range(1,7):
        for j in range(1,i+1):
          s=sum(cp(h) for h in range(p-i,p-j+1)); t=sum(c(h) for h in range(p-i,p-j+1))
          mn[(i,j)]=min(mn.get((i,j),99),s); mnc[(i,j)]=min(mnc.get((i,j),99),t)
for i in range(1,7): print(i,[ (j,mn[(i,j)],mnc[(i,j)]) for j in range(1,i+1)])
