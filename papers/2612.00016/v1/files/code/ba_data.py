"""B(a)（s′ < d、m(x) ≥ 2、主順序、Type II なし）の語の形を分類: x の他の下り h が d の前か後か、f_x と s′ の前後、Σ の最小。"""
import glob, collections
from prof import prof
seen=set(); mn=collections.defaultdict(lambda:99); cn=collections.Counter(); ex={}
for f in glob.glob('*.txt'):
  for w in open(f).read().split():
    if set(w)-set('+-') or w in seen or len(w)>1200: continue
    seen.add(w); u,cnt,W,tab=prof(w); n=len(w)
    P=[0]
    for t in range(n): P.append(P[-1]+u[t])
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
        if not (dx<tau<dy): continue
        if any(x-7<=q<=x+1 for q in T2): continue
        # s′: d′+1 の up（x → x+1）の最早の証人（高さ x−1）
        t=dy+1; h=x-1
        sp=next((s for s in range(t) if u[s]==h and P[t]-P[s]-(t-s)*h==-1),None)
        if sp is None or sp>dx: continue
        xd=[d for d in range(n) if w[d]=='-' and u[d]==x]
        if len(xd)<2: continue
        v=sum(val(d) for d in range(n) if w[d]=='-' and x-5<=u[d]<=x)
        hs=[d for d in xd if d!=dx]
        key=('h<d' if any(d<dx for d in hs) else '')+('h>d' if any(d>dx for d in hs) else '')+(' fx<s′' if first[x]<sp else ' fx>s′')
        cn[key]+=1
        if v<mn[key]: mn[key]=v; ex[key]=(w,x)
for k in sorted(mn): print(k,cn[k],"min",mn[k])
