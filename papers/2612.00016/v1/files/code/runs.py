"""T₁ の連続の長さ L ごとに、[x−5, x+L−1] の Σc と必要量 2L、Type II の混じり方を見る。"""
import sys, glob
from prof import prof
best={}; seen=set()
for f in glob.glob('*.txt'):
  for w in open(f).read().split():
    if set(w)-set('+-') or w in seen or len(w)>1200: continue
    seen.add(w); u,cnt,W,tab=prof(w); n=len(w)
    T1=set();T2=set()
    for d in range(n):
        if w[d]=='-' and cnt[d]==2: (T1 if d+1<n and w[d+1]=='+' else T2).add(u[d])
    c=lambda h:(4*tab[h][0]+tab[h][1] if h in tab else 0)
    for x in T1:
        if x-1 in T1: continue
        L=1
        while x+L in T1: L+=1
        s=sum(c(h) for h in range(x-5,x+L-1))
        s1=sum(c(h) for h in range(x,x+L-1))
        key=L
        cur=best.get(key)
        if cur is None or s<cur[0]: best[key]=(s,s1,f,len(w),x,[c(h) for h in range(x-5,x+L-1)],w if len(w)<200 else '')
for L in sorted(best): print(L,'need',2*L,best[L][:6]); 
for L in sorted(best):
  if best[L][6] and L>=3: print(L,best[L][6])
