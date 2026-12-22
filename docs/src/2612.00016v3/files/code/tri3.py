"""h, h+1, h+2 ∈ T₁ のときの c(h+i) の最小と、c(h)+c(h+1) などの最小。Type II が近くにあるかでも分ける。"""
import glob
from prof import prof
seen=set(); mins={}; ex={}
for f in glob.glob('*.txt'):
  for w in open(f).read().split():
    if set(w)-set('+-') or w in seen or len(w)>1200: continue
    seen.add(w); u,cnt,W,tab=prof(w); n=len(w)
    T1=set();T2=set()
    for d in range(n):
        if w[d]=='-' and cnt[d]==2: (T1 if d+1<n and w[d+1]=='+' else T2).add(u[d])
    c=lambda h:(4*tab[h][0]+tab[h][1] if h in tab else 0)
    cp=lambda h:c(h)-2*((h-1) in T2)
    for h in T1:
        if h+1 in T1 and h+2 in T1:
            t2=any(h-7<=q<=h+3 for q in T2)
            for name,v in [('c(h)',cp(h)),('c(h+1)',cp(h+1)),('c(h)+c(h+1)',cp(h)+cp(h+1)),('c(h-1)',cp(h-1)),('[h-5,h+1]',sum(cp(k) for k in range(h-5,h+2)))]:
                k=(t2,name)
                if v<mins.get(k,10**9): mins[k]=v; ex[k]=(f,len(w),h)
for k in sorted(mins): print(k,mins[k],ex[k])
