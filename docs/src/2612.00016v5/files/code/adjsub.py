"""隣り合う Type I（p, p+1）の部分窓 [p+i, p+j]（−5 ≤ i ≤ j ≤ 0）の Σ c′ の最小。順（d_p < d_{p+1}）と逆順で別に。"""
import sys
files=sys.argv[1:]; sys.argv=['x']
from prof import prof
mn={}; seen=set(); cntk={}
for f in files:
  for w in open(f).read().split():
    if set(w)-set('+-') or w in seen or len(w)>1200: continue
    seen.add(w); u,cnt,W,tab=prof(w); n=len(w)
    T1={};T2=set()
    for d in range(n):
        if w[d]=='-' and cnt[d]==2:
            if d+1<n and w[d+1]=='+': T1[u[d]]=d
            else: T2.add(u[d])
    cp=lambda h:(4*tab[h][0]+tab[h][1] if h in tab else 0)-2*((h-1) in T2)
    for p in T1:
        if p+1 not in T1: continue
        o='順' if T1[p]<T1[p+1] else '逆'
        cntk[o]=cntk.get(o,0)+1
        for i in range(-5,1):
            for j in range(i,1):
                v=sum(cp(h) for h in range(p+i,p+j+1))
                k=(o,i,j); mn[k]=min(mn.get(k,99),v)
print(cntk)
for o in ['順','逆']:
    print(o)
    for i in range(-5,1): print('  i',i,[(j,mn.get((o,i,j))) for j in range(i,1)])
