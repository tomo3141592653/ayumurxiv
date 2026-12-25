"""送り手 2 人の送り先の和集合（つながっているもの）の容量の最小を、型と高さの差ごとに。python3 pair_k.py exh N / file ..."""
import sys, itertools
args=sys.argv[1:]; sys.argv=['x']
from prof import prof
best={}; ex={}
def tgt(t,p): return (p-4,p-1) if t=='I' else (p+1,p+1)
def check(w):
    u,cnt,W,tab=prof(w); n=len(w)
    S=[]
    for d in range(n):
        if w[d]=='-' and cnt[d]==2: S.append(('I' if d+1<n and w[d+1]=='+' else 'II',u[d]))
    c=lambda h:4*tab[h][0]+tab[h][1] if h in tab else 0
    for (ta,pa),(tb,pb) in itertools.combinations(S,2):
        (a0,a1),(b0,b1)=tgt(ta,pa),tgt(tb,pb)
        if max(a0,b0)>min(a1,b1)+1: continue
        x,y=min(a0,b0),max(a1,b1)
        cap=sum(c(h) for h in range(x,y+1))
        key=tuple(sorted([(ta,0),(tb,pb-pa)])) if ta!=tb else (ta,tb,abs(pb-pa))
        if ta!=tb:
            pI,pII=(pa,pb) if ta=='I' else (pb,pa)
            key=('I','II',pII-pI)
        if cap<best.get(key,10**9): best[key]=cap; ex[key]=(len(w),w if len(w)<=40 else w[:40]+'…')
if args[0]=="exh":
    for n in range(1,int(args[1])+1):
        for tup in itertools.product("+-",repeat=n): check("".join(tup))
    print("exh",args[1])
else:
    for f in args[1:]:
        for line in open(f):
            w=line.split()[-1] if line.split() else ''
            if set(w)<=set("+-") and len(w)>3: check(w)
for k in sorted(best): print(k,"最小容量",best[k],ex[k])
