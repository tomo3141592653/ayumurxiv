"""(B₃) x, y = x+3 ∈ T₁（Type II なし [x−7, x+3]）の Case B（s_y < d_x）で、W = [s_y, d_x) の形（x からの高さ）と
post = [d_x, d_y] の形ごとに Σ_{x−5}^{x+2} c の最小を出す。b3b の設計の材料。"""
import glob, collections
from prof import prof
seen=set(); best={}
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
        if y not in T1 or any(x-7<=q<=x+3 for q in T2) or (x+1) in T1 or (x+2) in T1: continue
        dy=T1[y]; sy=wit(dy+1,y-2)
        if sy>dx: continue
        tot=sum(val(d) for d in downs if x-5<=u[d]<=x+2)
        Wsh=tuple(u[t]-x for t in range(sy,dx)); post=tuple(u[t]-x for t in range(dx,dy+1))
        key=(Wsh if len(Wsh)<=16 else ('長い',len(Wsh)), post if len(post)<=12 else ('長い',len(post)))
        if key not in best or tot<best[key]: best[key]=tot
for k,v in sorted(best.items(), key=lambda kv: kv[1])[:25]:
    print(v, 'W', k[0], 'post', k[1])
print('形の数', len(best))
