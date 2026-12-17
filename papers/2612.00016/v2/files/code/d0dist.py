"""2 回払う下り（高さ p）から一番近い払われない下り（D₀）の高さの差の最大と、語ごとの D₂/D₀ の最大。python3 d0dist.py exh N / file ..."""
import sys, itertools, collections
args=sys.argv[1:]; sys.argv=['x']
from prof import prof
mx=[-1,None]; ratio=[0,None]; hist=collections.Counter(); nod0=[0,None]
def check(w):
    u,cnt,W,tab=prof(w)
    D2=[h for h,v in tab.items() if v[2]]; D0=[h for h,v in tab.items() if v[0]]
    if not D2: return
    if not D0:
        nod0[0]+=1; nod0[1]=nod0[1] or w; return
    for p in D2:
        dist=min(abs(p-h) for h in D0); hist[dist]+=1
        if dist>mx[0]: mx[0]=dist; mx[1]=(len(w),w if len(w)<=40 else '')
    r=sum(v[2] for v in tab.values())/sum(v[0] for v in tab.values())
    if r>ratio[0]: ratio[0]=r; ratio[1]=(len(w),w if len(w)<=40 else '')
if args[0]=="exh":
    for n in range(1,int(args[1])+1):
        for tup in itertools.product("+-",repeat=n): check("".join(tup))
else:
    for f in args[1:]:
        for line in open(f):
            x=line.split(); wd=x[-1] if x else ''
            if set(wd)<=set("+-") and len(wd)>3: check(wd)
print('最大の距離',mx,'D₂/D₀ の最大',ratio,'D₂ があって D₀ が無い語',nod0[0],nod0[1]); print(sorted(hist.items()))
