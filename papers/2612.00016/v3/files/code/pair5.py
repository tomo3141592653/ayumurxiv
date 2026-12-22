"""R(−5,−1;1,1) の二人組（窓の和集合が区間になるもの）ごとに cap(和集合) − 4 の最小を出す。鍵は (型, 型, 高さの差)。"""
import sys
files=sys.argv[1:]; sys.argv=['x']
from prof import prof
best={}; seen=set()
for f in files:
  for w in open(f).read().split():
    if set(w)-set('+-') or w in seen or len(w)>1200: continue
    seen.add(w); u,cnt,W,tab=prof(w); n=len(w)
    c=lambda h:4*tab[h][0]+tab[h][1] if h in tab else 0
    S={}
    for d in range(n):
        if w[d]=='-' and cnt[d]==2: S[u[d]]='I' if d+1<n and w[d+1]=='+' else 'II'
    win=lambda p:(p-5,p-1) if S[p]=='I' else (p+1,p+1)
    for p in S:
      for q in S:
        if q<=p and not (S[p]=='I' and S[q]=='II'): continue
        if q==p: continue
        a,b=win(p); x,y=win(q)
        if max(a,x)>min(b,y)+1: continue
        lo,hi=min(a,x),max(b,y)
        key=(S[p],S[q],q-p)
        sl=sum(c(h) for h in range(lo,hi+1))-4
        if sl<best.get(key,(10**9,))[0]: best[key]=(sl,f,len(w))
for k in sorted(best,key=lambda k:(k[0],k[1],k[2])): print(k,best[k])
