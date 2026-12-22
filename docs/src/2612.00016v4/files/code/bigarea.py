"""Type I の p（Type II なし）で、W_p の p−2 以下の面積 A ごとに Σ_{p−5}^{p−1} c の最小（大面積版 I1 の形を見る）。"""
import glob, collections
from prof import prof
seen=set(); mn={}; ex={}
for f in glob.glob('*.txt'):
  for w in open(f).read().split():
    if set(w)-set('+-') or w in seen or len(w)>1200: continue
    seen.add(w); u,cnt,W,tab=prof(w); n=len(w)
    P=[0]
    for i in range(n): P.append(P[-1]+u[i])
    T1={};T2=set()
    for d in range(n):
        if w[d]=='-' and cnt[d]==2:
            if d+1<n and w[d+1]=='+': T1[u[d]]=d
            else: T2.add(u[d])
    c=lambda h:(4*tab[h][0]+tab[h][1] if h in tab else 0)
    for p,d in T1.items():
        if any(p-7<=q<=p for q in T2): continue
        t=d+1; L=p-2
        s=next((s for s in range(t) if u[s]==L and P[t]-P[s]-(t-s)*L==-1),None)
        A=sum(max(0,L-u[i]) for i in range(s,t))
        v=sum(c(h) for h in range(p-5,p))
        k=min(A,30)
        if v<mn.get(k,10**9): mn[k]=v; ex[k]=(f,len(w),p,[c(h) for h in range(p-5,p)])
for k in sorted(mn): print('A',k,'最小Σ',mn[k],ex[k])
