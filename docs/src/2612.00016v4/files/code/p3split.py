"""差 3 の組 (x, y = x+3)（Type II なし [x−7, x+3]）を s_y と d_x・s_x の位置で A / B-1 / B-2 に分け、
合計 Σ_{x−5}^{x+2} c の最小と、d_x より後の下りが [x−5, x+2] に払う単位の最小を見る。"""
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
    val=lambda d:4 if cnt[d]==0 else (1 if cnt[d]==1 else 0)
    downs=[d for d in range(n) if w[d]=='-']
    def wit(t,h): return next(s for s in range(t) if u[s]==h and P[t]-P[s]-(t-s)*h==-1)
    for x,dx in T1.items():
        y=x+3
        if y not in T1 or any(x-7<=q<=x+3 for q in T2): continue
        dy=T1[y]; sx=wit(dx+1,x-2); sy=wit(dy+1,y-2)
        case='A' if sy>dx else ('B-1' if sy<sx else 'B-2')
        U=lambda a,b,lo,hi: sum(val(d) for d in downs if a<=d<b and lo<=u[d]<=hi)
        tot=U(0,10**9,x-5,x+2); late=U(dx+1,10**9,x-5,x+2); early=U(0,dx+1,x-5,x-1)
        res[case].append((tot,early,late))
for k in sorted(res):
    v=res[k]; print(k,len(v),"合計 min",min(r[0] for r in v),"d_x以前[x−5,x−1] min",min(r[1] for r in v),"d_xより後 min",min(r[2] for r in v),
          " 合計≤9:",sorted(collections.Counter(r for r in v if r[0]<=9).items()))
