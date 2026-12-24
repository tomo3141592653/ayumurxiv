"""送り先の範囲ごとに、単独の送り手の容量の最小と、送り先が交わる送り手 2 人以上の区間の Hall の余裕の最小。python3 winsweep.py exh N / file ..."""
import sys, itertools
args=sys.argv[1:]; sys.argv=['x']
from prof import prof
RULES={'I[-4,-1] II[1,1]':((-4,-1),(1,1)),'I[-5,-1] II[1,1]':((-5,-1),(1,1)),'I[-5,0] II[0,2]':((-5,0),(0,2)),'I[-6,-1] II[1,2]':((-6,-1),(1,2)),'I[-6,0] II[-1,2]':((-6,0),(-1,2))}
single={k:10**9 for k in RULES}; multi={k:10**9 for k in RULES}
def check(w):
    u,cnt,W,tab=prof(w); n=len(w)
    T=[]
    for d in range(n):
        if w[d]=='-' and cnt[d]==2: T.append(('I' if d+1<n and w[d+1]=='+' else 'II',u[d]))
    if not T: return
    c=lambda h:4*tab[h][0]+tab[h][1] if h in tab else 0
    for k,(r1,r2) in RULES.items():
        iv=[(P+(r1 if t=='I' else r2)[0],P+(r1 if t=='I' else r2)[1]) for t,P in T]
        for a,b in iv: single[k]=min(single[k],sum(c(h) for h in range(a,b+1))-2)
        lo=min(a for a,b in iv); hi=max(b for a,b in iv)
        pre={}; s=0
        for x in range(lo,hi+1):
            cap=0
            for y in range(x,hi+1):
                cap+=c(y)
                kk=sum(1 for a,b in iv if x<=a and b<=y)
                if kk>=2: multi[k]=min(multi[k],cap-2*kk)
if args[0]=="exh":
    for n in range(1,int(args[1])+1):
        for tup in itertools.product("+-",repeat=n): check("".join(tup))
else:
    for f in args[1:]:
        for line in open(f):
            x=line.split(); wd=x[-1] if x else ''
            if set(wd)<=set("+-") and 3<len(wd)<=400: check(wd)
for k in RULES: print(k,'単独の余裕の最小',single[k],'2人以上の区間の余裕の最小',multi[k])
