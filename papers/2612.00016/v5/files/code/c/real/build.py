"""params の解から語の種を作る（前置きと深い束の形は無作為、右の仕上げ (p,q) は払いが合うものを探す）。値の小さい順に real/seeds.txt へ"""
import sys,random,time
sys.path.insert(0,'../b2/back')
from guide import charges
T="y 0 ^1d 0 -1 0d -1 -2 -3 -4 -3a -2a -1a -2 -1a 0u -1 -2 -3 -4 -5 . -5a -4a -3a -4 -5 . -5d [~] -5a -4a -5 [~] -5a".split()
sols=[(4,1,(2,4),(7,11)),(4,1,(2,4),(5,15))]
random.seed(int(sys.argv[1])); t0=time.time()
from functools import lru_cache
@lru_cache(None)
def cnt(n,h,b):  # あと n 歩、いまの深さ h、これから踏む時刻の深さの和 b
    if n==0: return int(h==0 and b==0)
    t=0
    for c in(1,-1):
        if h+c>=0 and b-(h+c)>=0: t+=cnt(n-1,h+c,b-h-c)
    return t
def deep(j,b):  # 2j+1 時刻、高さ ≤ −6、Σ(−6−u)=b の一様に無作為な道
    h=0; p=[-6]; n=2*j
    while n:
        w=[cnt(n-1,h+c,b-h-c) if h+c>=0 and b-h-c>=0 else 0 for c in(1,-1)]
        c=random.choices((1,-1),w)[0]; h+=c; b-=h; n-=1; p.append(-6-h)
    return p
def val(w,x):
    u,k=charges(w); d={u[i]:i for i in range(len(w)) if k[i]=='d'}
    miss=[h for h in(x,x+1,x+2) if h not in d or w[d[h]+1]!='+']
    s=sum({'u':4,'a':1,'b':1,'d':0}[k[i]] for i in range(len(w)) if w[i]=='-' and x-5<=u[i]<=x+1)-2*sum(q in d and w[d[q]+1]=='-' for q in range(x-6,x+2))
    return len(miss),s
best={}
while time.time()-t0<float(sys.argv[2]):
    s=random.choice(sols); it=iter(s); P=[]
    for t in T:
        if t=='y': a=next(it); P+=[1,2,1]+[2,1]*a
        elif t[0]=='^': P+=[1]+[2,1]*next(it)
        elif t=='[~]': P+=deep(*next(it))[::-1]
        elif t=='.': P.append(-6)
        else: P.append(int(t.rstrip('uabd')))
    P=P[::-1]
    # 前置き: 深い所で上下してから −5 へ。始まりは x から見て −D
    D=random.randint(6,14); h=-D; pre=[h]
    for _ in range(random.randint(0,40)):
        h+=random.choice((1,-1)); h=min(h,-6); 
        if h!=pre[-1]: pre.append(h)
    while pre[-1]<-6: pre.append(pre[-1]+1)
    base=pre+P; x=-base[0]
    if x<0: continue
    p=12  # 仕上げ: (2,1)^p, 2, 3, (2,3)^q, 4, 5…
    r=[]
    for p in range(0,60,1):
        pass
    # d_{x+1} の窓: 高さ 1 からの和が −1 になる p を計算で決める
    i1=max(i for i in range(len(base)-1) if base[i]==1 and base[i+1]==0)
    S=sum(v-1 for v in base[i1:])  # 今まで（最後は高さ 1）
    p=-1-S  # 高さ2 の時刻を p 回足す（最後の r は高さ 2 で数えない）
    if p<0: continue
    post=[2,1]*p+[2]
    dy=max(i for i in range(len(base)-1) if base[i]==2 and base[i+1]==1)
    S2=sum(v-2 for v in base[dy:]+post); q=-1-S2
    if q<0: continue
    U=base+post+[3,2]*q+[3,4,5,6,7,8]
    w=''.join('+' if b>a else '-' for a,b in zip(U,U[1:])); m,sc=val(w,x)
    if (m,sc) not in best: best[m,sc]=(w,x); print(m,sc,len(w),flush=True)
with open(f'real/seeds_{sys.argv[1]}.txt','w') as f:
    for (m,s),(w,x) in sorted(best.items())[:40]: print(m,s,x,w,file=f)
