"""Type I の群（高さの間隔がすべて 2 以下で続く Type I の、連続した部分列）ごとに Σ_{lo−4}^{hi−2} c′ − 2|G| の最小を、間隔の並び別に出す。"""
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
    L=sorted(T1)
    for i in range(len(L)):
        for j in range(i,len(L)):
            if j>i and L[j]-L[j-1]>2: break
            lo,hi=L[i],L[j]
            s=sum(cp(h) for h in range(lo-4,hi-1))-2*(j-i+1)
            key=tuple(L[k+1]-L[k] for k in range(i,j))
            key=key if len(key)<=3 else key[:3]+('…',)
            if s<mn.get(key,(99,))[0]: mn[key]=(s,f,len(w),[cp(h) for h in range(lo-4,hi-1)])
for k in sorted(mn,key=lambda k:(len(k),k)): print(k,mn[k])
