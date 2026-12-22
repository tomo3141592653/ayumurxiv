"""agy の制約 2 の確認: h, h+1 が Type I（2 回払う下り）で m(h+1) ≤ 2, m(h+2) ≤ 3 なら t₂(h)（h+2 への初到達）< d_{h+1}。
条件なしの版（隣り合う Type I なら常に t₂(h) < d_{h+1} か）も数える。python3 c2check.py exh N / file ..."""
import sys, itertools
args=sys.argv[1:]; sys.argv=['x']
from prof import prof
stat={'cond':0,'cond_bad':0,'all':0,'all_bad':0}; ex=[]
def check(w):
    u,cnt,W,tab=prof(w); n=len(w)
    first={}
    for i in range(n+1):
        first.setdefault(u[i],i)
    m={}
    for d in range(n):
        if w[d]=='-': m[u[d]]=m.get(u[d],0)+1
    t1={}
    for d in range(n):
        if w[d]=='-' and cnt[d]==2 and d+1<n and w[d+1]=='+': t1[u[d]]=d
    for h,dh in t1.items():
        if h+1 in t1:
            d1=t1[h+1]; t2=first.get(h+2,10**9)
            stat['all']+=1
            if not t2<d1: stat['all_bad']+=1
            if m.get(h+1,0)<=2 and m.get(h+2,0)<=3:
                stat['cond']+=1
                if not t2<d1: stat['cond_bad']+=1; ex.append(w)
if args[0]=="exh":
    for n in range(1,int(args[1])+1):
        for tup in itertools.product("+-",repeat=n): check("".join(tup))
        print(n,stat,flush=True)
else:
    for f in args[1:]:
        for line in open(f):
            w=line.split()[-1] if line.split() else ''
            if set(w)<=set("+-") and len(w)>3: check(w)
    print(stat)
print("例",ex[:3])
