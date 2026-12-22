"""Type II が近くにある Type I の送り手で、c′ の局所の和の最小（I1′、組の和集合）。T₂ の位置ごと。"""
import glob
from prof import prof
seen=set(); mn={}; ex={}
for f in glob.glob('*.txt'):
  for w in open(f).read().split():
    if set(w)-set('+-') or w in seen or len(w)>1200: continue
    seen.add(w); u,cnt,W,tab=prof(w); n=len(w)
    T1=set();T2=set()
    for d in range(n):
        if w[d]=='-' and cnt[d]==2: (T1 if d+1<n and w[d+1]=='+' else T2).add(u[d])
    c=lambda h:(4*tab[h][0]+tab[h][1] if h in tab else 0)
    cp=lambda h:c(h)-2*((h-1) in T2)
    for x in T1:
        near=tuple(sorted(q-x for q in T2 if x-7<=q<=x+4))
        if not near: continue
        for g in (0,1,2,3,4):
            if g and x+g not in T1: continue
            top=x+g
            v=sum(cp(h) for h in range(x-5,top)) if g else sum(cp(h) for h in range(x-5,x))
            k=(g,near)
            if v<mn.get(k,10**9): mn[k]=v; ex[k]=(f,len(w),x)
need={0:4,1:10,2:12,3:8,4:8}
for k in sorted(mn):
    flag=' ←' if mn[k]<need[k[0]] else ''
    print(k,mn[k],ex[k],flag)
