"""ladder_test4 の変種: b2b.py の使い方（Hmin=0、T より前に L₀ まで上がってよい、H=6、Type II は 1〜2 個）。
もとの説明: ladder_ilp の複数 Type II（t2, outj をタプルで）の健全性検査。乱数の語で、L1..L7 の Type II の高さの集合 S（1〜2 個、
各々の D₂ に B 窓がある）を取り、実際の値 = 数える高さ（1..5 から outj を除く）の D₂ でない下り + 各 outj の窓の外の下り
+ Σ (A₋ − 4) + 補題 D の外の単位 と ILP の最小を比べる。python3 ladder_test4.py seed trials"""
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
random.seed(seed); bad=0; tested=0; multi=0; tr=0
while tested<trials and tr<trials*3000:
    tr+=1
    n=random.randint(60,200); pu=random.choice([0.5,0.53,0.56])
    w=''.join('+' if random.random()<pu else '-' for _ in range(n))
    G=['+-+---+++-+','---+++','+-+---+++-+-+']   # Type II の仕掛けを差し込む
    for _ in range(random.randint(2,5)):
        p=random.randint(0,len(w)); w=w[:p]+random.choice(G)+w[p:]
    u,cnt,bwin=charges(w)
    D2={}; T2=set()
    for d in range(n):
        if w[d]=='-' and cnt[d]>=2:
            D2[u[d]]=d
            if not (d+1<n and w[d+1]=='+'): T2.add(u[d])
    if not T2: continue
    for x in sorted(set(u)):
        S=sorted(x-qh for qh in T2 if 2<=x-qh<=7)
        if len(S)<1: continue
        ok=True; win={}
        for j in S:
            qh=x-j; d=D2[qh]
            if d not in bwin: ok=False; break
            sig,tau=bwin[d]
            if u[tau]!=qh+1: ok=False; break
            Am=sum(qh-u[t] for t in range(sig,tau) if u[t]<qh)
            win[j]=(sig,tau,Am)
        if not ok: continue
        fx=next((t for t in range(n+1) if u[t]==x+1), None)   # L₋₁ に届く前（T より前は ≤ L₀）
        lim=fx if fx is not None else n+1
        Ts=[t for t in range(1,lim) if u[t]==x-1]
        if not Ts: continue
        T=random.choice(Ts)
        L=lambda t: x-u[t]
        cands={}
        for s in range(T):
            jj=L(s)
            if 2<=jj<=6:
                S_=-sum(jj-L(q) for q in range(s,T))
                cands.setdefault((jj,S_),s)
        if not cands: continue
        reqs=random.sample(sorted(cands),min(len(cands),random.randint(1,3)))
        p0=min(cands[r] for r in reqs)
        OUTS=tuple(j-1 for j in S if 1<=j-1<=6)
        reg=[t for t in range(p0,T) if w[t]=='-' and 0<=L(t)<=6]
        real=sum(1 for t in reg if cnt[t]<=1 and L(t) not in OUTS)
        for j in S:
            if j-1 in OUTS:
                sig,tau,Am=win[j]
                real+=sum(1 for t in reg if L(t)==j-1 and not (sig<=t<tau))
                if j>=3: real+=Am-4
        implied=[]
        for h in ():
            hh=x-h
            if hh in D2 and h not in S and h+2 not in S and (h+2) not in OUTS and D2[hh] < T and not any(w[t]=='-' and u[t]==x-h-2 for t in range(T,n)):
                implied.append(h)
                if p0<=D2[hh]<T and not any(cnt[t]<=1 and L(t)==h+2 for t in reg):
                    real+=1
        cntH=[h for h in range(0,7) if h not in OUTS]
        b,_=solve(reqs,(),H=6,Hmin=0,t2=tuple(S),outj=OUTS,count=cntH,fresh=True,t2x=True)
        tested+=1; multi+=len(S)>=2
        if b is not None and b>real:
            bad+=1; print('健全でない?', w, 'x',x,'S',S,'T',T,'reqs',reqs,'ILP',b,'real',real)
        break
print('検査',tested,'複数',multi,'反例',bad)
