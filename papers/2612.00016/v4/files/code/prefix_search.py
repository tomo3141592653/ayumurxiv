"""W と f_x 以降を固定し、s′ より前（高さ ≤ x−1、最後は x−2）を山登りで探して Σ_{x−5}^{x} c を小さくする。
python3 prefix_search.py x "W の L 番号" "f_x 以降の x 基準の高さ" 試行回数"""
import sys, random
from prof import prof
x=int(sys.argv[1]); Wk=[int(v) for v in sys.argv[2].split()]; tail=[int(v) for v in sys.argv[3].split()]
iters=int(sys.argv[4]) if len(sys.argv)>4 else 20000
seed=int(sys.argv[5]) if len(sys.argv)>5 else 1
random.seed(seed)
def build(pre):   # pre: 高さ（絶対）の列、0 から始まり x−2 で終わる
    u=pre+[x-k for k in Wk]+[x+t for t in tail]
    return ''.join('+' if b>a else '-' for a,b in zip(u,u[1:]))
def score(pre):
    w=build(pre); u,cnt,W,tab=prof(w); n=len(w)
    T1={};T2=set()
    for d in range(n):
        if w[d]=='-' and cnt[d]==2:
            if d+1<n and w[d+1]=='+': T1[u[d]]=d
            else: T2.add(u[d])
    if x not in T1 or x+1 not in T1 or any(x-7<=q<=x+1 for q in T2): return 1000
    dx=T1[x]; dy=T1[x+1]
    v=sum(4 if cnt[d]==0 else (1 if cnt[d]==1 else 0) for d in range(n) if w[d]=='-' and x-5<=u[d]<=x)
    return v
def valid(pre):
    return pre[0]==0 and pre[-1]==x-2 and all(h<=x-1 for h in pre) and all(abs(b-a)==1 for a,b in zip(pre,pre[1:]))
def randwalk(L):
    while True:
        p=[0]
        for _ in range(L-1):
            p.append(p[-1]+random.choice([-1,1]))
            if p[-1]>x-1: p[-1]-=2
        # 最後を x−2 に寄せる
        while p[-1]<x-2: p.append(p[-1]+1)
        while p[-1]>x-2: p.append(p[-1]-1)
        if valid(p): return p
def mutate(p):
    q=p[:]
    i=random.randrange(1,len(q)-1)
    op=random.random()
    if op<0.4:   # 山と谷を入れる
        h=q[i]
        if random.random()<0.5 and h+1<=x-1: q[i:i]=[h,h+1]
        else: q[i:i]=[h,h-1]
    elif op<0.7 and len(q)>4:   # 山か谷を消す
        for j in range(1,len(q)-1):
            k=random.randrange(1,len(q)-1)
            if k+1<len(q) and q[k-1]==q[k+1]:
                del q[k:k+2]; break
    else:   # 一点を反転（a, a±1, a → a, a∓1, a）
        if q[i-1]==q[i+1]:
            q[i]=2*q[i-1]-q[i]
    return q if valid(q) else p
best=None
for restart in range(max(1,iters//2000)):
    p=randwalk(random.randint(30,70)); s=score(p)
    for it in range(2000):
        q=mutate(p); t=score(q)
        if t<=s or random.random()<0.02: p,s=q,t
        if best is None or s<best[0]: best=(s,p[:])
print("最小", best[0]); print("語", build(best[1]))
