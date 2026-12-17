"""B で払う記録の上り → その窓（最も古い証人から）の中の、A で払われない下りへの 1 対 1 の割り当てができるか。
python3 bwin.py exh N  /  python3 bwin.py rand 本数 種"""
import sys, itertools, random
def analyze(w):
    n=len(w);u=[0];P=[0]
    for c in w: P.append(P[-1]+u[-1]); u.append(u[-1]+(1 if c=='+' else -1))
    Achg=set(); Bups=[]
    for t in range(n):
        if w[t]!='+':continue
        q=u[t];h=q-1
        smin=next((s for s in range(t) if u[s]==h and P[t]-P[s]-(t-s)*h==-1),None)
        if smin is None:continue
        a=next((d for d in range(t-1,-1,-1) if w[d]=='-' and u[d]==q+1),None)
        if a is not None: Achg.add(a)
        else: Bups.append((t,smin))
    free=[d for d in range(n) if w[d]=='-' and d not in Achg]
    adj=[[d for d in free if s<=d<t] for t,s in Bups]
    match={}
    def aug(i,seen):
        for d in adj[i]:
            if d in seen: continue
            seen.add(d)
            if d not in match or aug(match[d],seen): match[d]=i; return True
        return False
    ok=sum(aug(i,set()) for i in range(len(Bups)))
    return len(Bups)-ok, len(Bups), len(free)
mode=sys.argv[1]
if mode=="exh":
    for n in range(1,int(sys.argv[2])+1):
        bad=0;ex=None
        for tup in itertools.product("+-",repeat=n):
            w="".join(tup); d,_,_=analyze(w)
            if d>0:
                bad+=1; ex=ex or w
        print(n,"破れる語",bad,ex,flush=True)
else:
    random.seed(int(sys.argv[3])); worst=(0,None)
    for k in range(int(sys.argv[2])):
        n=random.randint(20,200); p=random.choice([0.55,0.6,0.65,0.7])
        w="".join("+" if random.random()<p else "-" for _ in range(n))
        d,b,f=analyze(w)
        if d>worst[0]: worst=(d,w)
    print("最大の不足",worst)
