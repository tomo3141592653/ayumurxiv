"""ladder_ilp の健全性検査（本物の払われ方つき）。乱数の語から各下りの払われ方（A/B、2026-12 の規則）を計算し、
高さ x と時刻 T（u(T) = x−1 = L1、T より前は x に来ていない）を選び、実在する証人から要求を作る。
補題 D の行（implied）は「L_h の D2 が Type I で、L_{h+2} の下りが T 以降に無い」高さだけに使う。
実際の値 = 区間 [p0, T) の L1..L5 の D2 でない下りの数 + 補題 D の単位が区間の外に落ちた分。ILP の最小がこれ以下かを見る。
python3 ladder_test2.py seed trials [fresh]"""
import random, sys
from ladder_ilp import solve
def charges(w):
    n=len(w); u=[0]; P=[0]
    for c in w: P.append(P[-1]+u[-1]); u.append(u[-1]+(1 if c=='+' else -1))
    cnt=[0]*n
    for t in range(n):
        if w[t]!='+': continue
        q=u[t]; h=q-1
        smin=next((s for s in range(t) if u[s]==h and P[t]-P[s]-(t-s)*h==-1),None)
        if smin is None: continue
        a=next((d for d in range(t-1,-1,-1) if w[d]=='-' and u[d]==q+1),None)
        if a is not None: cnt[a]+=1; continue
        b=next(d for d in range(smin,t) if w[d]=='-' and u[d]==q-1); cnt[b]+=1
    return u,cnt
seed=int(sys.argv[1]); trials=int(sys.argv[2]); fresh=len(sys.argv)>3
random.seed(seed); bad=0; tested=0
for tr in range(trials):
    n=random.randint(40,160)
    w=''.join(random.choice('+-') for _ in range(n))
    u,cnt=charges(w)
    D2={}; T2=set()
    for d in range(n):
        if w[d]=='-' and cnt[d]>=2:
            D2[u[d]]=d
            if not (d+1<n and w[d+1]=='+'): T2.add(u[d])
    # x と T を選ぶ
    xs=sorted(set(u))
    random.shuffle(xs)
    for x in xs[:3]:
        fx=next((t for t in range(n+1) if u[t]==x), None)
        lim=fx if fx is not None else n+1
        Ts=[t for t in range(1,lim) if u[t]==x-1 and u[t-1]==x-2]
        if not Ts: continue
        T=random.choice(Ts)
        L=lambda t: x-u[t]   # L 番号
        cands={}
        for s in range(T):
            j=L(s)
            if 2<=j<=5:
                S=-sum(j-L(q) for q in range(s,T))
                cands.setdefault((j,S),s)
        if not cands: continue
        reqs=random.sample(sorted(cands),min(len(cands),random.randint(1,3)))
        p0=min(cands[r] for r in reqs)
        reg=[d for d in range(p0,T) if w[d]=='-' and 1<=L(d)<=5]
        real=sum(1 for d in reg if cnt[d]<=1)
        implied=[]
        for h in (1,2,3):
            hh=x-h
            if hh in D2 and hh not in T2 and (x-h-2) not in T2 and D2[hh] < T and not any(w[d]=='-' and u[d]==x-h-2 for d in range(T,n)):
                implied.append(h)
                if p0<=D2[hh]<T and not any(cnt[d]<=1 and L(d)==h+2 for d in reg):
                    real+=1
        # T2 が L1..L7 にあると ILP の Type II なしの前提（深い入口が D2 でない）が崩れる
        if any((x-h) in T2 for h in range(1,8)): continue
        b,_=solve(reqs,(),implied=tuple(implied),fresh=fresh)
        tested+=1
        if b is not None and b>real:
            bad+=1; print('健全でない?', w, 'x',x,'T',T,'reqs',reqs,'implied',implied,'ILP',b,'real',real)
print('検査',tested,'反例',bad)
