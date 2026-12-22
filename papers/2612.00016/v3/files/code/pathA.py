"""道 A（agy 案）: A は Prop 7.2 のまま（t より前で最後の q+1 からの下りに 1）。記録の上り（q から、q+1 からの下りがまだ無い）は、
最も古い証人の窓の中の、高さ q と q−1 からの下りに 1 を好きに分けてよい。各下りの受け取りの最大 λ を最小にする線形計画。
python3 pathA.py exh N / rand 本数 種 / file ファイル..."""
import sys, itertools, random
import numpy as np
from scipy.optimize import linprog
def lam(w):
    n=len(w);u=[0];P=[0]
    for c in w: P.append(P[-1]+u[-1]); u.append(u[-1]+(1 if c=='+' else -1))
    loadA=[0]*n; recs=[]
    for t in range(n):
        if w[t]!='+':continue
        q=u[t];h=q-1
        smin=next((s for s in range(t) if u[s]==h and P[t]-P[s]-(t-s)*h==-1),None)
        if smin is None:continue
        a=next((d for d in range(t-1,-1,-1) if w[d]=='-' and u[d]==q+1),None)
        if a is not None: loadA[a]+=1
        else: recs.append([d for d in range(smin,t) if w[d]=='-' and u[d] in (q,q-1)])
    if not recs: return max(loadA) if any(loadA) else 0
    var=[(r,d) for r,ds in enumerate(recs) for d in ds]; nv=len(var)+1
    c=np.zeros(nv); c[-1]=1
    Aeq=np.zeros((len(recs),nv)); 
    for j,(r,d) in enumerate(var): Aeq[r,j]=1
    downs=sorted({d for _,d in var}|{d for d in range(n) if loadA[d]})
    Aub=np.zeros((len(downs),nv)); bub=np.zeros(len(downs))
    idx={d:i for i,d in enumerate(downs)}
    for j,(r,d) in enumerate(var): Aub[idx[d],j]=1
    for d in downs: Aub[idx[d],-1]=-1; bub[idx[d]]=-loadA[d]
    res=linprog(c,A_ub=Aub,b_ub=bub,A_eq=Aeq,b_eq=np.ones(len(recs)),bounds=[(0,None)]*nv,method="highs")
    return res.fun
if __name__=="__main__":
    m=sys.argv[1]; worst=(0,None)
    if m=="exh":
        for n in range(1,int(sys.argv[2])+1):
            for tup in itertools.product("+-",repeat=n):
                w="".join(tup); v=lam(w)
                if v>worst[0]+1e-9: worst=(v,w)
            print(n,"最大の λ",round(worst[0],4),worst[1],flush=True)
    elif m=="rand":
        random.seed(int(sys.argv[3]))
        for k in range(int(sys.argv[2])):
            n=random.randint(20,150); p=random.choice([0.55,0.6,0.65,0.7])
            w="".join("+" if random.random()<p else "-" for _ in range(n)); v=lam(w)
            if v>worst[0]+1e-9: worst=(v,w)
        print("最大の λ",round(worst[0],4),worst[1])
    else:
        for f in sys.argv[2:]:
            for line in open(f):
                w=line.split()[-1]
                if set(w)<=set("+-") and len(w)>3: print(f,len(w),round(lam(w),4))
