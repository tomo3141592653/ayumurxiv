"""ladder_ilp の健全性の乱択検査: T で L1・それより前は ≤ L1 の乱歩を作り、実在する証人から要求を選び、
実際の「下り − D2 の余地」（各高さで深い入口でない下りが一本でもあれば 1 引く）が ILP の最小以上かを見る。"""
import random, sys, os
ABOVE = os.environ.get("ABOVE") == "1"   # T より前に x, x+1（L₀, L₋₁）へ出てよい版を確かめる
from ladder_ilp import solve
random.seed(int(sys.argv[1]) if len(sys.argv)>1 else 1)
bad=0
for trial in range(int(sys.argv[2]) if len(sys.argv)>2 else 60):
    # 後ろ向きに作る: 時刻 T を 0 として、k = L 番号（1 が L1）。T−1 は L2。
    n=random.randint(10,40)
    ks=[1,2]
    while len(ks)<n:
        k=ks[-1]+random.choice([-1,1])
        if k<(-1 if ABOVE else 1): k=k+2
        ks.append(min(k,9))
    K=ks[::-1]   # 前から: K[0] .. K[-1]=1 (T)
    T=len(K)-1
    # 前から見た下り: t で K[t+1]=K[t]+1
    downs=[t for t in range(T) if K[t+1]==K[t]+1]
    # 証人候補: 各時刻 w (<T) の (j=K[w], S=-Σ_{[w,T)}(j-K[t]))
    cands={}
    for w in range(T):
        j=K[w]
        if (1 if ABOVE else 3)<=j<=5:
            S=-sum(j-K[t] for t in range(w,T))
            cands.setdefault((j,S),w)
    if not cands: continue
    reqs=random.sample(sorted(cands),min(len(cands),random.randint(1,3)))
    wmin=min(cands[r] for r in reqs)
    # 実際: wmin 以降の下り、深い入口判定
    def deep(t):
        h=K[t]; q=t+1
        while q<=T and K[q]>h:
            if K[q]>=h+2: return True
            q+=1
        return False
    real=0
    for h in range(0 if ABOVE else 1,6):
        ds=[t for t in downs if t>=wmin and K[t]==h]
        real+=len(ds)-(1 if any(not deep(t) for t in ds) else 0)
    best,_=solve(reqs, Hmin=-1, count=range(0,6)) if ABOVE else solve(reqs)
    if best is None or best>real:
        bad+=1; print("不健全?", reqs, "ILP", best, "実際", real, K)
print("不一致", bad)
