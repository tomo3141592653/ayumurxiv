"""R(A1,−1;1,1) の Hall の超過 2k − cap を、区間に入る送り手の組 (Type I の数, Type II の数) ごとに最大で出す（既定 A1 = −5）。 python3 hall5.py [-a A1] ファイル ..."""
import sys
args=sys.argv[1:]; A1=-5
if args[:1]==['-a']: A1=int(args[1]); args=args[2:]
sys.argv=['x']
from prof import prof
best={}; ex={}; seen=set()
def check(w,f):
    u,cnt,W,tab=prof(w); n=len(w)
    T1={};T2={}
    for d in range(n):
        if w[d]=='-' and cnt[d]==2:
            D=T1 if d+1<n and w[d+1]=='+' else T2
            D[u[d]]=D.get(u[d],0)+1
    if not T1 and not T2: return
    hs=[h for h in tab]+[p+A1 for p in T1]+[p+1 for p in T2]
    lo,hi=min(hs),max(hs)
    c={h:4*tab[h][0]+tab[h][1] if h in tab else 0 for h in range(lo,hi+1)}
    for x in range(lo,hi+1):
        cap=0
        for y in range(x,hi+1):
            cap+=c[y]
            k1=sum(T1.get(p,0) for p in range(x-A1,y+2)); k2=sum(T2.get(p,0) for p in range(x-1,y))
            if k1+k2==0: continue
            e=2*(k1+k2)-cap; key=(min(k1,4),min(k2,3))
            if e>best.get(key,-10**9): best[key]=e; ex[key]=(f,len(w),x,y,[c[h] for h in range(x,y+1)])
for f in args:
    for w in open(f).read().split():
        if set(w)-set('+-') or w in seen or len(w)>1200: continue
        seen.add(w); check(w,f)
for k in sorted(best): print(k, best[k], ex[k])
