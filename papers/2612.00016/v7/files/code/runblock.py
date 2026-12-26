"""Type I の連なり（隣り合う高さに続く Type I、長さ r）ごとに（--sub なら連なりの中のすべての部分 x..y で）Σ_{p−5}^{p+r−3} c′ − 4r の最小を r 別に出す。"""
import sys
SUB=1 if sys.argv[1:2]==['--sub'] else 0
files=[a for a in sys.argv[1:] if a!='--sub']; sys.argv=['x']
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
    for p in T1:
        if SUB==0 and p-1 in T1: continue
        R=1
        while p+R in T1: R+=1
        for r in ([R] if SUB==0 else range(1,R+1)):
            s=sum(cp(h) for h in range(p-5,p+r-2))-4*r
            k=min(r,6)
            if s<mn.get(k,(99,))[0]: mn[k]=(s,f,len(w),[cp(h) for h in range(p-5,p+r-2)])
for k in sorted(mn): print(k,mn[k])
