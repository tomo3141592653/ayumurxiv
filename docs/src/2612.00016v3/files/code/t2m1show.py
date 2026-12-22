"""p−1 が Type II の Type I p の実例: Σ_{p−5}^{p−1} c が小さい順に、d_{p−1}, d_p の時刻、W_p の始まり s、W_p の相対高さの列、(D₀,D₁,D₂)。"""
import sys
files=sys.argv[1:]; sys.argv=['x']
from prof import prof
seen=set(); ex=[]
for f in files:
  for w in open(f).read().split():
    if set(w)-set('+-') or w in seen or len(w)>1200: continue
    seen.add(w); u,cnt,W,tab=prof(w); n=len(w); P=[0]
    for i in range(n): P.append(P[-1]+u[i])
    T1={};T2={}
    for d in range(n):
        if w[d]=='-' and cnt[d]==2:
            (T1 if d+1<n and w[d+1]=='+' else T2)[u[d]]=d
    c=lambda h:(4*tab[h][0]+tab[h][1] if h in tab else 0)
    for p,d in T1.items():
        if p-1 not in T2 or any(p-6<=x<=p-2 for x in T2): continue
        t=d+1; hh=u[t]-1
        ss=[x for x in range(t) if u[x]==hh and P[t]-P[x]-(t-x)*hh==-1]
        v=sum(c(h) for h in range(p-5,p))
        ex.append((v,f,len(w),p,'D',T2[p-1],'d',d,'s',ss[0],[c(h) for h in range(p-5,p+1)],[u[x]-p for x in range(ss[0],d+1)][:40]))
ex.sort()
for e in ex[:6]: print(e)
print('件数',len(ex))
