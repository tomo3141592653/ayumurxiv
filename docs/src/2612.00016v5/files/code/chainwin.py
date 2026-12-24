"""Type I の鎖で、隣り合う要素の時刻の順と、上の要素の証人窓 [s_{q+1}, d_{q+1}] が下の要素 d_q を含むかを数える。 python3 chainwin.py 語のファイル ..."""
import sys, collections
from prof import prof
stat=collections.Counter()
for f in sys.argv[1:]:
  for w in open(f).read().split():
    if set(w)-set('+-'): continue
    u,cnt,W,tab=prof(w); n=len(w); P=[0]
    for i in range(n): P.append(P[-1]+u[i])
    d1={u[d]:d for d in range(n) if w[d]=='-' and cnt[d]==2 and d+1<n and w[d+1]=='+'}
    for q,dq in d1.items():
      if q+1 not in d1: continue
      dr=d1[q+1]; t=dr+1; h=u[t]-1
      ss=[s for s in range(t) if u[s]==h and P[t]-P[s]-(t-s)*h==-1]
      order='上が後' if dr>dq else '上が先'
      inc = '含む' if ss and ss[0] <= dq else '含まない'
      incl = '最後の証人も含む' if ss and ss[-1] <= dq else ''
      stat[(order,inc,incl)]+=1
for k,v in sorted(stat.items()): print(k,v)
