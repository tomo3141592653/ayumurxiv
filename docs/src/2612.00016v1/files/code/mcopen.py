"""(MC) の各語で e0, e1, f, g の払われ方と証人（最も遅いもの）の位置を出す。"""
import glob, collections
from prof import prof
seen=set(); stat=collections.Counter(); mn=collections.defaultdict(lambda:99)
for fn in glob.glob('*.txt'):
  for w in open(fn).read().split():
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
    def wits(t,h): return [s for s in range(t) if u[s]==h and P[t]-P[s]-(t-s)*h==-1]
    for x,dx in T1.items():
        if x+1 not in T1 or any(x-7<=q<=x+1 for q in T2): continue
        dy=T1[x+1]; tau=first.get(x+2,10**9)-1
        if not (dx<tau<dy): continue
        sp=wits(dy+1,x-1)[0]
        if not sp<dx: continue
        if sum(1 for d in range(n) if w[d]=='-' and u[d]==x)!=1 or first[x]!=dx: continue
        Wd=[d for d in range(sp,dy+1) if w[d]=='-' and u[d]<=x-1]
        N=tuple(sum(1 for d in Wd if u[d]==x-1-k) for k in range(4))
        if N!=(2,1,1,0): continue
        e0=next(d for d in Wd if u[d]==x-1 and u[d+2]==x-3); e1=e0+1; f=e0+2
        g=next(d for d in Wd if u[d]==x-1 and d!=e0)
        ch=lambda d:'0' if cnt[d]==0 else 'c'
        k=sum(1 for d in (e0,e1,f,g) if cnt[d]==0)
        w1=wits(e0+4,x-4); w2=wits(e0+3,x-5)
        e1B= cnt[e1]==1 and not w1
        key=(k, 'e1B' if e1B else 'e1A' if cnt[e1]==1 else 'e1:0', ('w1<w2' if (w1 and w2 and max(w1)<max(w2)) else 'w2<w1' if (w1 and w2) else '-'))
        tot=sum(val(d) for d in range(n) if w[d]=='-' and x-5<=u[d]<=x)
        stat[key]+=1; mn[key]=min(mn[key],tot)
for k in sorted(stat,key=str): print(k,stat[k],"合計 min",mn[k])
