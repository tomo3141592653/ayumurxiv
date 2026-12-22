"""ladder_ilp の t2x（Type II の区切り f、Eq、Computation 1）の健全性検査。
乱数の語で、高さ q = x − j（j = 3..6）が Type II の D₂ を持ち、L1..L7 にほかの Type II が無いものを選ぶ。
実際の値 = [p0, T) の L1..L5（L_{j−1} を除く）の D₂ でない下り + [p0, T) の L_{j−1} の q の B 窓の外の下り + (A₋(q) − 4) + 補題 D の外の単位。
ILP の最小がこれ以下かを見る。python3 ladder_test3.py seed trials"""
import random, sys
from ladder_ilp import solve
def charges(w):
    n=len(w); u=[0]; P=[0]
    for c in w: P.append(P[-1]+u[-1]); u.append(u[-1]+(1 if c=='+' else -1))
    cnt=[0]*n; bwin={}
    for t in range(n):
        if w[t]!='+': continue
        q=u[t]; h=q-1
        smin=next((s for s in range(t) if u[s]==h and P[t]-P[s]-(t-s)*h==-1),None)
        if smin is None: continue
        a=next((d for d in range(t-1,-1,-1) if w[d]=='-' and u[d]==q+1),None)
        if a is not None: cnt[a]+=1; continue
        b=next(d for d in range(smin,t) if w[d]=='-' and u[d]==q-1); cnt[b]+=1
        bwin[b]=(smin,t)   # 窓 [σ, τ)、τ = 記録の上り
    return u,cnt,bwin
seed=int(sys.argv[1]); trials=int(sys.argv[2])
random.seed(seed); bad=0; tested=0; gain=0
tr=0
while tested<trials and tr<trials*2000:
    tr+=1
    n=random.randint(60,200); pu=random.choice([0.5,0.53,0.56])
    w=''.join('+' if random.random()<pu else '-' for _ in range(n))
    u,cnt,bwin=charges(w)
    D2={}; T2=set()
    for d in range(n):
        if w[d]=='-' and cnt[d]>=2:
            D2[u[d]]=d
            if not (d+1<n and w[d+1]=='+'): T2.add(u[d])
    for qh in T2:
        d=D2[qh]
        if d not in bwin: continue
        sig,tau=bwin[d]
        if u[tau]!=qh+1: continue
        Am=sum(qh-u[t] for t in range(sig,tau) if u[t]<qh)
        for j in (3,4,5,6):
            x=qh+j
            if any((x-h) in T2 for h in range(1,8) if h!=j): continue
            fx=next((t for t in range(n+1) if u[t]==x), None)
            lim=fx if fx is not None else n+1
            Ts=[t for t in range(1,lim) if u[t]==x-1 and u[t-1]==x-2]
            if not Ts: continue
            T=random.choice(Ts)
            L=lambda t: x-u[t]
            cands={}
            for s in range(T):
                jj=L(s)
                if 2<=jj<=5:
                    S=-sum(jj-L(q) for q in range(s,T))
                    cands.setdefault((jj,S),s)
            if not cands: continue
            reqs=random.sample(sorted(cands),min(len(cands),random.randint(1,3)))
            p0=min(cands[r] for r in reqs)
            reg=[t for t in range(p0,T) if w[t]=='-' and 1<=L(t)<=5]
            real=sum(1 for t in reg if cnt[t]<=1 and L(t)!=j-1)
            real+=sum(1 for t in reg if L(t)==j-1 and not (sig<=t<tau))
            real+=Am-4
            implied=[]
            for h in (1,2,3):
                hh=x-h
                if hh in D2 and hh not in T2 and (x-h-2) not in T2 and h+2!=j-1 and D2[hh] < T and not any(w[t]=='-' and u[t]==x-h-2 for t in range(T,n)):
                    implied.append(h)
                    if p0<=D2[hh]<T and not any(cnt[t]<=1 and L(t)==h+2 for t in reg):
                        real+=1
            cntH=[h for h in range(1,6) if h!=j-1]
            b0,_=solve(reqs,(),implied=tuple(implied),t2=j,outj=j-1,count=cntH,fresh=True)
            b,_=solve(reqs,(),implied=tuple(implied),t2=j,outj=j-1,count=cntH,fresh=True,t2x=True)
            tested+=1
            if b is not None and b0 is not None and b>b0: gain+=1
            if b is not None and b>real:
                bad+=1; print('健全でない?', w, 'x',x,'j',j,'T',T,'reqs',reqs,'implied',implied,'ILP',b,'real',real,'A-',Am)
print('検査',tested,'反例',bad,'t2x で上がった',gain)
