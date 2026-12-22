"""Type I の鎖 [a,b]（長さ 2 以上）で、鎖の中の高さ h ∈ [a, b−1] の c(h) の最小と、Σ_{a}^{b−1} c − 2(k−1) の最小を見る。"""
import sys, collections
from prof import prof
seen=set(); mins=collections.defaultdict(lambda:10**9); slack=collections.defaultdict(lambda:(10**9,None))
pos=collections.defaultdict(lambda:10**9)
for f in sys.argv[1:]:
  for w in open(f).read().split():
    if set(w)-set('+-') or w in seen or len(w)>1200: continue
    seen.add(w); u,cnt,W,tab=prof(w); n=len(w)
    c=lambda h:4*tab[h][0]+tab[h][1] if h in tab else 0
    T1=sorted({u[d] for d in range(n) if w[d]=='-' and cnt[d]==2 and d+1<n and w[d+1]=='+'})
    S=set(T1)
    for a in T1:
      if a-1 in S: continue
      b=a
      while b+1 in S: b+=1
      k=b-a+1
      if k<2: continue
      for h in range(a,b): pos[h-a]=min(pos[h-a],c(h))
      s=sum(c(h) for h in range(a,b))-2*(k-1)
      if s<slack[k][0]: slack[k]=(s,f)
print('鎖の中の c(a+i) の最小', dict(sorted(pos.items())[:8]))
print('Σ_{a}^{b−1} c − 2(k−1) の最小', {k:v for k,v in sorted(slack.items())})
