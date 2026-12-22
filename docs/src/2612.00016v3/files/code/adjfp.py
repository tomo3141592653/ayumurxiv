"""隣り合う Type I で、p への初到達 f_p と窓の始まり s（t₁(p) の証人、最も遅い）, s′ の前後。python3 adjfp.py exh N / file ..."""
import sys, itertools, collections
args=sys.argv[1:]; sys.argv=['x']
from prof import prof
C=collections.Counter()
def wit(u,P,t,h):
    return next((s for s in range(t-1,-1,-1) if u[s]==h and P[t]-P[s]-(t-s)*h==-1),None)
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
        fp=first[p]; fp1=first[p+1]
        C[("s≥f_p" if s>=fp else "s<f_p", "s′≥f_p" if s2>=fp else "s′<f_p", "s′≥f_{p+1}" if s2>=fp1 else "s′<f_{p+1}")]+=1
if args[0]=="exh":
    for n in range(1,int(args[1])+1):
        for tup in itertools.product("+-",repeat=n): check("".join(tup))
else:
    for f in args[1:]:
        for line in open(f):
            x=line.split(); wd=x[-1] if x else ''
            if set(wd)<=set("+-") and len(wd)>3: check(wd)
for k,v in C.most_common(): print(v,k)
