"""差 4 の組 (x, y = x+4)（Type II なし [x−7, x+4]）で、Σ_{x−5}^{x+3} c と、その内訳 [x−5, x−2]・x−1・[x, x+3] の最小を見る。"""
import glob, collections
from prof import prof
seen=set(); rows=[]
for f in glob.glob('*.txt'):
  for w in open(f).read().split():
    if set(w)-set('+-') or w in seen or len(w)>1200: continue
    seen.add(w); u,cnt,W,tab=prof(w); n=len(w)
    T1={};T2=set()
    for d in range(n):
        if w[d]=='-' and cnt[d]==2:
            if d+1<n and w[d+1]=='+': T1[u[d]]=d
            else: T2.add(u[d])
    c=collections.Counter()
    for d in range(n):
        if w[d]=='-': c[u[d]]+= 4 if cnt[d]==0 else (1 if cnt[d]==1 else 0)
    for x in T1:
        y=x+4
        if y not in T1 or any(x-7<=q<=y for q in T2) or any(x+g in T1 for g in (1,2,3)): continue
        lo=sum(c[h] for h in range(x-5,x-1)); mid=c[x-1]; hi=sum(c[h] for h in range(x,x+4))
        rows.append((lo+mid+hi,lo,mid,hi))
print('組', len(rows))
print('合計の最小', min(r[0] for r in rows), ' [x−5,x−2] 最小', min(r[1] for r in rows), ' [x,x+3] 最小', min(r[3] for r in rows))
for r in sorted(rows)[:12]: print(r)
