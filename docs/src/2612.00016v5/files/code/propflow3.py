"""比例の分け方（Type II の 2 単位を先に引いた残りに比例）: Type I（高さ P）は 2 単位を p−4..p−1 に容量 c(h) に比例して、Type II は P+1 に 2 単位。各高さの負荷 − 容量の最大を出す。python3 propflow.py exh N / file ..."""
import sys, itertools
from fractions import Fraction as F
args=sys.argv[1:]; sys.argv=['x']
from prof import prof
worst=[F(-10**9),None]
import os
THR=int(os.environ.get("THR","2"))
def check(w):
    u,cnt,W,tab=prof(w); n=len(w)
    T1=set();T2=set()
    for d in range(n):
        if w[d]=='-' and cnt[d]==2:
            (T1 if d+1<n and w[d+1]=='+' else T2).add(u[d])
    if not T1 and not T2: return
    c0=lambda h:4*tab[h][0]+tab[h][1] if h in tab else 0
    c=lambda h:max(0,c0(h)-2*((h-1) in T2))
    load={}
    for P in T1:
        big=[h for h in range(P-4,P) if c(h)>=THR]
        use=big if sum(c(h) for h in big)>=2 else [h for h in range(P-4,P)]
        S=sum(c(h) for h in use)
        if S==0: load[P-1]=load.get(P-1,0)+2; continue
        for h in use:
            if c(h): load[h]=load.get(h,F(0))+F(2*c(h),S)
    pass
    for h,l in load.items():
        e=l-c(h)
        if e>worst[0]: worst[0]=e; worst[1]=(len(w),h,w if len(w)<=50 else '')
if args[0]=="exh":
    for n in range(1,int(args[1])+1):
        for tup in itertools.product("+-",repeat=n): check("".join(tup))
        print(n,float(worst[0]),worst[1],flush=True)
else:
    for f in args[1:]:
        for line in open(f):
            x=line.split(); wd=x[-1] if x else ''
            if set(wd)<=set("+-") and len(wd)>3: check(wd)
    print(float(worst[0]),worst[1])
