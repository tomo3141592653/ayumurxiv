"""時間の窓の版: 2 回払う下り d ごとに 2 単位を、d を払う A の上りの（最も古い）証人の窓と B の上りの窓の中にある下りへ配る。
受け手は払われない下り 4、1 回払う下り 1 まで。最大流で配れない量（不足）を出す。python3 winflow.py file ... / exh N"""
import sys, itertools, collections
args=sys.argv[1:]; sys.argv=['x','0','0','0','0','file']
from typeflow import maxflow
def check(w):
    n=len(w);u=[0];P=[0]
    for c in w: P.append(P[-1]+u[-1]); u.append(u[-1]+(1 if c=='+' else -1))
    cnt=[0]*n; win=collections.defaultdict(list)
    for t in range(n):
        if w[t]!='+':continue
        q=u[t];h=q-1
        smin=next((s for s in range(t) if u[s]==h and P[t]-P[s]-(t-s)*h==-1),None)
        if smin is None:continue
        a=next((d for d in range(t-1,-1,-1) if w[d]=='-' and u[d]==q+1),None)
        if a is None: a=next(d for d in range(smin,t) if w[d]=='-' and u[d]==q-1)
        cnt[a]+=1; win[a].append((smin,t))
    cap={}; need=0
    for d in range(n):
        if w[d]=='-' and cnt[d]==2:
            cap[('S',('s',d))]=2; need+=2
            for s,t in win[d]:
                for x in range(s,t):
                    if w[x]=='-' and cnt[x]<2: cap[(('s',d),('r',x))]=2
        if w[d]=='-' and cnt[d]<2: cap[(('r',d),'T')]=4 if cnt[d]==0 else 1
    return need-maxflow(cap,'S','T') if need else 0
if args[0]=="exh":
    for n in range(1,int(args[1])+1):
        bad=0;ex=None
        for tup in itertools.product("+-",repeat=n):
            w="".join(tup)
            if check(w)>0: bad+=1; ex=ex or w
        print(n,"配れない語",bad,ex,flush=True)
else:
    for f in args[1:]:
        for line in open(f):
            w=line.split()[-1]
            if set(w)<=set("+-") and len(w)>3:
                r=check(w)
                if r>0: print(f,len(w),"不足",r,w[:80])
    print("ファイル終わり")
