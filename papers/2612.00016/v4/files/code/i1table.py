"""(I1) の内訳: Type I（近くに Type II なし）ごとに (c(p−2), c(p−1)) の値（4 以上は 4 にまとめる）別の Σ_{p−5}^{p−3} c の最小。"""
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
        k=(min(c(p-2),4),min(c(p-1),4))
        v=sum(c(h) for h in range(p-5,p-2))
        if v<mn.get(k,(99,))[0]: mn[k]=(v,f,len(w),[c(h) for h in range(p-5,p)])
for k in sorted(mn): print('c(p−2),c(p−1) =',k,'Σ_{p−5}^{p−3} c の最小',mn[k][0],mn[k][1:])
