"""単独の Type I（高さ P）の周りの容量の和の最小: [P−4,P−1], [P−5,P−1], [P−4,P], [P−3,P−1], [P−2,P−1]。python3 singlewin.py exh N / file ..."""
import sys, itertools, collections
args=sys.argv[1:]; sys.argv=['x']
from prof import prof
R={'[P−4,P−1]':(-4,-1),'[P−5,P−1]':(-5,-1),'[P−4,P]':(-4,0),'[P−3,P−1]':(-3,-1),'[P−2,P−1]':(-2,-1),'[P−4,P−2]':(-4,-2)}
best={k:(10**9,None) for k in R}
hist=collections.Counter()
def check(w):
    u,cnt,W,tab=prof(w); n=len(w)
    c=lambda h:4*tab[h][0]+tab[h][1] if h in tab else 0
    for d in range(n):
        if w[d]=='-' and cnt[d]==2 and d+1<n and w[d+1]=='+':
            P=u[d]
            for k,(a,b) in R.items():
                v=sum(c(h) for h in range(P+a,P+b+1))
                if v<best[k][0]: best[k]=(v,(len(w),w if len(w)<=40 else ''))
            hist[sum(c(h) for h in range(P-4,P))]+=1
if args[0]=="exh":
    for n in range(1,int(args[1])+1):
        for tup in itertools.product("+-",repeat=n): check("".join(tup))
else:
    for f in args[1:]:
        for line in open(f):
            x=line.split(); wd=x[-1] if x else ''
            if set(wd)<=set("+-") and len(wd)>3: check(wd)
for k,v in best.items(): print(k,v)
print(sorted(hist.items())[:12])
