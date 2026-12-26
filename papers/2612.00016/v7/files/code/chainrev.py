"""隣り合う Type I で上の段の方が先に来る（逆順）例を探し、Σ_{p−4}^{p} c と Σ_{p−5}^{p} c を出す。"""
import sys
from prof import prof
seen=set()
for f in sys.argv[1:]:
  for w in open(f).read().split():
    if set(w)-set('+-') or w in seen: continue
    seen.add(w)
    u,cnt,W,tab=prof(w); n=len(w)
    c=lambda h:4*tab[h][0]+tab[h][1] if h in tab else 0
    d1={u[d]:d for d in range(n) if w[d]=='-' and cnt[d]==2 and d+1<n and w[d+1]=='+'}
    for p,dp in d1.items():
      if p+1 in d1 and d1[p+1]<dp:
        print(f, len(w), 'p',p,'d_p',dp,'d_p+1',d1[p+1],'Σ[p-4,p]',sum(c(h) for h in range(p-4,p+1)),'Σ[p-5,p]',sum(c(h) for h in range(p-5,p+1)), 'c',[c(h) for h in range(p-5,p+2)])
