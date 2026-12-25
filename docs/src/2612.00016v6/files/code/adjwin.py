"""隣り合う Type I（p, p+1）で、t₁(p) の窓 W（p−2 基準）と t₁(p+1) の窓 W′（p−1 基準）の中の、高さごとの下りの本数と払われ方。python3 adjwin.py file ..."""
import sys
args=sys.argv[1:]; sys.argv=['x']
from prof import prof
def wit(u,P,t,h):
    return next((s for s in range(t-1,-1,-1) if u[s]==h and P[t]-P[s]-(t-s)*h==-1),None)
out=[]
def check(w):
    u,cnt,W,tab=prof(w); n=len(w)
    P=[0]
    for i in range(n): P.append(P[-1]+u[i])
    t1={u[d]:d for d in range(n) if w[d]=='-' and cnt[d]==2 and d+1<n and w[d+1]=='+'}
    for p in t1:
        if p+1 not in t1: continue
        d=t1[p]; d2=t1[p+1]
        s=wit(u,P,d+1,p-2); s2=wit(u,P,d2+1,p-1)
        def comp(a,b,L):
            r={}
            for i in range(a,b+1):
                if w[i]=='-' and u[i]<=L: r.setdefault(u[i]-L,[]).append(cnt[i])
            return {k:r[k] for k in sorted(r,reverse=True)}
        c=[4*tab[h][0]+tab[h][1] if h in tab else 0 for h in range(p-4,p+1)]
        out.append((sum(c[1:3]),len(w),c,comp(s,d,p-2),comp(s2,d2,p-1)))
for f in args:
    for line in open(f):
        x=line.split()
        wd=x[-1] if x else ''
        if set(wd)<=set("+-") and len(wd)>3: check(wd)
out.sort(key=lambda r:r[0])
for r in out[:12]: print("c(p−3)+c(p−2)",r[0],"len",r[1],"c(p−4..p)",r[2],"\n   W（p−2 基準、高さ差:払い回数）",r[3],"\n   W′（p−1 基準）",r[4])
