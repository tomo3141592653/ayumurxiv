"""差 2 の組 (x, y = x+2)（Type II なし [x−7, x+2]）を、d_x と d_y の順、s_y（d_y+1 の最早の証人、高さ x）と d_x の前後で分け、
合計 Σ_{x−5}^{x+1} c、d_x 以前の [x−5,x−1] の単位、d_x より後の [x−5,x+1] の単位の最小を出す。"""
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
        y=x+2
        if y not in T1 or any(x-7<=q<=x+2 for q in T2): continue
        dy=T1[y]; sy=wit(dy+1,y-2)
        order='d_x<d_y' if dx<dy else 'd_y<d_x'
        case=order+(' s_y>d_x' if sy>dx else ' s_y<d_x')
        U=lambda a,b,lo,hi: sum(val(d) for d in downs if a<=d<b and lo<=u[d]<=hi)
        res[case].append((U(0,10**9,x-5,x+1),U(0,dx+1,x-5,x-1),U(dx+1,10**9,x-5,x+1)))
for k in sorted(res):
    v=res[k]; print(k,len(v),"合計 min",min(r[0] for r in v),"d_x以前 min",min(r[1] for r in v),"d_xより後 min",min(r[2] for r in v),
          "合計≤12:",sorted(collections.Counter(r for r in v if r[0]<=12).items()))
