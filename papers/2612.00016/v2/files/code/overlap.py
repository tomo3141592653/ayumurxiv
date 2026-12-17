"""決定的な送り方で、同じ高さ h に 2 人以上の送り手が重なる場合を、送り手の並び（どの高さのどの枝から何単位）ごとに数え、余裕 c(h) − T(h) の最小を出す。
python3 overlap.py exh N / rand 本数 種 / file ..."""
import sys, itertools, random, collections
args=sys.argv[1:]; sys.argv=['x']
from prof import prof
def senders(w):
    u,cnt,W,tab=prof(w); n=len(w)
    c=lambda h: 4*tab[h][0]+tab[h][1] if h in tab else 0
    S=collections.defaultdict(list)
    for d in range(n):
        if w[d]!='-' or cnt[d]!=2: continue
        p=u[d]
        if not (d+1<n and w[d+1]=='+'): S[p+1].append(("II",-1,2)); continue
        if c(p-2)>=2: S[p-2].append(("Ia",2,2))
        elif c(p-2)==1:
            S[p-2].append(("Ib",2,1))
            if c(p-3)>=1: S[p-3].append(("Ib3",3,1))
            elif c(p-4)>=1: S[p-4].append(("Ib4",4,1))
            else: S[p-1].append(("Ib1",1,1))
        else:
            if c(p-3)>=1 and c(p-4)>=1: S[p-3].append(("Ic34",3,1)); S[p-4].append(("Ic34",4,1))
            else: S[p-3].append(("Ic33",3,2))
    return S,tab,c
stat={}
def go(w):
    S,tab,c=senders(w)
    for h,L in S.items():
        if len(L)<2: continue
        sig=tuple(sorted((a,b) for a,b,_ in L)); T=sum(x for *_,x in L)
        sl=c(h)-T
        if sig not in stat or sl<stat[sig][0]: stat[sig]=(sl,tab.get(h),w)
        stat.setdefault(("数",sig),0); stat[("数",sig)]+=1
if args[0]=="exh":
    for n in range(1,int(args[1])+1):
        for tup in itertools.product("+-",repeat=n): go("".join(tup))
elif args[0]=="rand":
    random.seed(int(args[2]))
    for k in range(int(args[1])):
        n=random.randint(20,250); p=random.choice([0.55,0.6,0.65,0.7,0.75])
        go("".join("+" if random.random()<p else "-" for _ in range(n)))
else:
    for f in args[1:]:
        for line in open(f):
            w=line.split()[-1]
            if set(w)<=set("+-") and len(w)>3: go(w)
for sig,v in sorted(((k,v) for k,v in stat.items() if k[0]!="数"), key=lambda x:x[1][0]):
    print("重なり",sig,"回数",stat[("数",sig)],"最小の余裕",v[0],"(D0,D1,D2)",v[1],"例",v[2][:80])
