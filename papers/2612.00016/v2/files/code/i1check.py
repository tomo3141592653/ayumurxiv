"""(I1) の確認: Type I p ごとに Σ_{p−5}^{p−1} c′ を出し、4 未満があれば場合（Type II の位置、c(p−2), c(p−1)、p−1 の型）と一緒に出す。全体の最小と件数も。"""
import sys
files=sys.argv[1:]; sys.argv=['x']
from prof import prof
seen=set(); tot=0; bad=0; mins={}
for f in files:
  for w in open(f).read().split():
    if set(w)-set('+-') or w in seen or len(w)>1200: continue
    seen.add(w); u,cnt,W,tab=prof(w); n=len(w)
    T1=set();T2=set()
    for d in range(n):
        if w[d]=='-' and cnt[d]==2: (T1 if d+1<n and w[d+1]=='+' else T2).add(u[d])
    c=lambda h:(4*tab[h][0]+tab[h][1] if h in tab else 0)
    for p in T1:
        tot+=1
        t2=tuple(x-p for x in sorted(T2) if p-6<=x<=p-1)
        v=sum(c(h)-2*((h-1) in T2) for h in range(p-5,p))
        k=t2
        mins[k]=min(mins.get(k,99),v)
        if v<4: bad+=1; print('破れ',f,len(w),p,v,t2)
print('Type I の数',tot,'破れ',bad)
for k in sorted(mins): print('近くの Type II（p からのずれ）',k,'Σ c′ の最小',mins[k])
