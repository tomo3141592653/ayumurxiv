"""隣の組 (x, x+1) の時刻の順（d=d_x, d′=d_{x+1}, τ=x+2 への記録の up）と Type II の有無ごとに Σ_{x−5}^{x} c′ の最小。"""
import glob, collections
from prof import prof
seen=set(); mn=collections.defaultdict(lambda:99); cn=collections.Counter()
for f in glob.glob('*.txt'):
  for w in open(f).read().split():
    if set(w)-set('+-') or w in seen or len(w)>1200: continue
    seen.add(w); u,cnt,W,tab=prof(w); n=len(w)
    T1={};T2=set()
    for d in range(n):
        if w[d]=='-' and cnt[d]==2:
            if d+1<n and w[d+1]=='+': T1[u[d]]=d
            else: T2.add(u[d])
    first={}
    for t in range(n+1): first.setdefault(u[t],t)
    val=lambda d:4 if cnt[d]==0 else (1 if cnt[d]==1 else 0)
    for x,dx in T1.items():
        if x+1 not in T1: continue
        dy=T1[x+1]; tau=first.get(x+2,10**9)-1
        order=''.join(k for _,k in sorted([(dx,'d'),(dy,"d′"),(tau,'τ')]))
        t2=any(x-7<=q<=x+1 for q in T2)
        v=sum(val(d) for d in range(n) if w[d]=='-' and x-5<=u[d]<=x)-2*sum(1 for h in range(x-5,x+1) if h-1 in T2)
        k=(order,'TypeII近く' if t2 else 'なし'); mn[k]=min(mn[k],v); cn[k]+=1
for k in sorted(mn): print(k,cn[k],"min",mn[k])
