"""隣の組の主順序（Type II なし）を s′（d′+1 の最早の証人、高さ x−1）と d_x の前後で分け、単位の出どころを見る。
I: [s′, d_x) の下り、P: s′ より前、Lt: d_x より後。高さは [x−5, x]。"""
import glob, collections
from prof import prof
seen=set(); res=collections.defaultdict(list)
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
    downs=[d for d in range(n) if w[d]=='-']
    for x,dx in T1.items():
        if x+1 not in T1 or any(x-7<=q<=x+1 for q in T2): continue
        dy=T1[x+1]; tau=first.get(x+2,10**9)-1
        if not (dx<tau<dy): continue
        t=dy+1; h=x-1
        sp=next(s for s in range(t) if u[s]==h and P[t]-P[s]-(t-s)*h==-1)
        U=lambda a,b,lo,hi: sum(val(d) for d in downs if a<=d<b and lo<=u[d]<=hi)
        if sp<dx:
            key='s′<d_x'
            rec=(U(0,10**9,x-5,x), U(sp,dx,x-5,x-1), U(0,sp,x-5,x-1), U(dx+1,10**9,x-5,x), U(0,10**9,x,x))
        else:
            key='s′>d_x'
            rec=(U(0,10**9,x-5,x), U(0,dx+1,x-5,x-1), U(dx+1,10**9,x-5,x), U(sp,dy+1,x-5,x), U(0,10**9,x,x))
        res[key].append(rec)
for k,v in res.items():
    print(k,len(v),"min 合計",min(r[0] for r in v))
    names=['合計','[s′,d_x)','s′より前','d_xより後','c(x)'] if k=='s′<d_x' else ['合計','d_x以前','d_xより後','W′内','c(x)']
    for i in range(1,5): print("  ",names[i],"min",min(r[i] for r in v), " 合計≤13 の行:",sorted(set(r for r in v if r[0]<=13))[:8] if i==1 else "")
