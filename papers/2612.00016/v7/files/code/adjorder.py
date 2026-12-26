"""隣り合う Type I（p, p+1）の時刻の並び: s（t₁(p) の証人のうち最も遅いもの）, d, s′, d′, τ_p（p+2 への初到達の上り）, τ_{p+1}。python3 adjorder.py exh N / file ..."""
import sys, itertools, collections
args=sys.argv[1:]; sys.argv=['x']
from prof import prof
cnt_ord=collections.Counter(); ex={}
def wit(u,P,t,h,latest=True):
    rng=range(t-1,-1,-1) if latest else range(t)
    return next((s for s in rng if u[s]==h and P[t]-P[s]-(t-s)*h==-1),None)
def check(w):
    u,cnt,W,tab=prof(w); n=len(w)
    P=[0]
    for i in range(n): P.append(P[-1]+u[i])
    t1={u[d]:d for d in range(n) if w[d]=='-' and cnt[d]==2 and d+1<n and w[d+1]=='+'}
    first={}
    for i in range(n+1): first.setdefault(u[i],i)
    for p in t1:
        if p+1 not in t1: continue
        d=t1[p]; d2=t1[p+1]
        s=wit(u,P,d+1,p-2); s2=wit(u,P,d2+1,p-1)
        tp=first.get(p+2,10**9)-1; tq=first.get(p+3,10**9)-1
        ev=sorted([(s,'s'),(d,'d'),(s2,"s'"),(d2,"d'"),(tp,'τp'),(tq,'τq')])
        key=' < '.join(k for _,k in ev)
        cnt_ord[key]+=1; ex.setdefault(key,(len(w),w if len(w)<=40 else ''))
if args[0]=="exh":
    for n in range(1,int(args[1])+1):
        for tup in itertools.product("+-",repeat=n): check("".join(tup))
else:
    for f in args[1:]:
        for line in open(f):
            w=line.split()[-1] if line.split() else ''
            if set(w)<=set("+-") and len(w)>3: check(w)
for k,v in cnt_ord.most_common(): print(v,k,ex[k])
