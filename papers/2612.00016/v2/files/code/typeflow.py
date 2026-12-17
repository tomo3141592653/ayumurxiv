"""型ごとの送り先で 4/3 の配分ができるか（最大流）。Type II（深い谷）は高さ p+a2..p+b2、Type I は p+a1..p+b1 へ 2 単位。
受け手: 払われない下り 4、1 回払う下り 1。python3 typeflow.py a1 b1 a2 b2 exh N / file ..."""
import sys, itertools, collections
args=sys.argv[1:]; sys.argv=['x']
from prof import prof
a1,b1,a2,b2=map(int,args[:4])
def maxflow(cap, s, t):
    flow=0
    adj=collections.defaultdict(dict)
    for (x,y),c in cap.items(): adj[x][y]=adj[x].get(y,0)+c; adj[y].setdefault(x,0)
    while True:
        par={s:None}; q=[s]
        while q and t not in par:
            x=q.pop(0)
            for y,c in adj[x].items():
                if c>0 and y not in par: par[y]=x; q.append(y)
        if t not in par: return flow
        f=10**9; y=t
        while par[y] is not None: f=min(f,adj[par[y]][y]); y=par[y]
        y=t
        while par[y] is not None: adj[par[y]][y]-=f; adj[y][par[y]]+=f; y=par[y]
        flow+=f
def check(w):
    u,cnt,W,tab=prof(w); n=len(w)
    cap={}; need=0
    for d in range(n):
        if w[d]!='-' or cnt[d]!=2: continue
        p=u[d]; typ=1 if d+1<n and w[d+1]=='+' else 2
        a,b=(a1,b1) if typ==1 else (a2,b2)
        cap[('S',('d',d))]=2; need+=2
        for h in range(p+a,p+b+1): cap[(('d',d),('h',h))]=2
    for h,(x0,x1,x2) in tab.items(): cap[(('h',h),'T')]=4*x0+x1
    if not need: return 0
    return need-maxflow(cap,'S','T')
if args[4]=="exh":
    for n in range(1,int(args[5])+1):
        bad=0; ex=None
        for tup in itertools.product("+-",repeat=n):
            w="".join(tup)
            if check(w)>0: bad+=1; ex=ex or w
        print(n,"配れない語",bad,ex,flush=True)
else:
    for f in args[5:]:
        for line in open(f):
            w=line.split()[-1]
            if set(w)<=set("+-") and len(w)>3:
                r=check(w)
                if r>0: print(f,len(w),"不足",r)
    print("ファイル終わり")
