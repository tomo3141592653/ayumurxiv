"""(B₁) 主順序・Type II なしで c(x) = 0（m(x) = 1）のとき、f_x < d_x がありうるか、W′ の深さ M′・(N0..N3)・d より後の面積 を数える。"""
import glob, collections
from prof import prof
seen=set(); res=collections.Counter(); mn=collections.defaultdict(lambda:99)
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
        t=dy+1; sp=next(s for s in range(t) if u[s]==x-1 and P[t]-P[s]-(t-s)*(x-1)==-1)
        mx=sum(1 for d in downs if u[d]==x)
        Wd=[d for d in downs if sp<=d<=dy and u[d]<=x-1]
        N=tuple(sum(1 for d in Wd if u[d]==x-1-k) for k in range(6))
        M=max([x-1-u[d]+1 for d in Wd],default=0)
        aft=sum(max(0,x-1-u[i]) for i in range(dx+1,dy+1))
        tot=sum(val(d) for d in downs if x-5<=u[d]<=x)
        key=('sp<d' if sp<dx else 'sp>d', 'm(x)=1' if mx==1 else 'm(x)>1', 'f_x<d' if first[x]<dx else 'f_x=d', M, N[:M])
        res[key]+=1; mn[key]=min(mn[key],tot)
for k in sorted(res,key=str): print(k,res[k],"合計 min",mn[k])
