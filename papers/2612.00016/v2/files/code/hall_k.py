"""R(−4,−1;1,1) の Hall の超過を、区間に入る送り手の数 k ごとに最大で出す。python3 hall_k.py exh N / file ..."""
import sys, itertools
args=sys.argv[1:]; sys.argv=['x']
from prof import prof
best={}; ex={}
def check(w):
    u,cnt,W,tab=prof(w); n=len(w)
    T1={};T2={}
    for d in range(n):
        if w[d]=='-' and cnt[d]==2:
            D=T1 if d+1<n and w[d+1]=='+' else T2
            D[u[d]]=D.get(u[d],0)+1
    if not T1 and not T2: return
    hs=[h for h in tab]+[p-4 for p in T1]+[p+1 for p in T2]
    lo,hi=min(hs),max(hs)
    c={h:4*tab[h][0]+tab[h][1] if h in tab else 0 for h in range(lo,hi+1)}
    for x in range(lo,hi+1):
        cap=0
        for y in range(x,hi+1):
            cap+=c[y]
            k1=sum(T1.get(p,0) for p in range(x+4,y+2)); k2=sum(T2.get(p,0) for p in range(x-1,y))
            k=k1+k2
            if k==0: continue
            e=2*k-cap
            if e>best.get(k,-10**9): best[k]=e; ex[k]=(w,x,y,k1,k2,[c[h] for h in range(x,y+1)])
if args[0]=="exh":
    for n in range(1,int(args[1])+1):
        for tup in itertools.product("+-",repeat=n): check("".join(tup))
        print(n,sorted(best.items()),flush=True)
else:
    for f in args[1:]:
        for line in open(f):
            w=line.split()[-1] if line.split() else ''
            if set(w)<=set("+-") and len(w)>3: check(w)
    print(sorted(best.items()))
for k in sorted(ex):
    w,x,y,k1,k2,cs=ex[k]; print(k,"最大超過",best[k],"len",len(w),"区間",x,y,"TypeI",k1,"TypeII",k2,"c",cs, w if len(w)<=40 else w[:40]+"…")
