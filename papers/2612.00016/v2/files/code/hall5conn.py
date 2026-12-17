"""R(−5,−1;1,1) で、窓がつながった（隣の送り手の高さの差が 4 以下の）送り手のかたまりごとに cap(和集合) − 2k の最小を、(Type I の数, Type II の数) 別に出す。"""
import sys
args=sys.argv[1:]; sys.argv=['x']
from prof import prof
best={}; ex={}; seen=set()
for f in args:
  for w in open(f).read().split():
    if set(w)-set('+-') or w in seen or len(w)>1200: continue
    seen.add(w); u,cnt,W,tab=prof(w); n=len(w)
    c=lambda h:4*tab[h][0]+tab[h][1] if h in tab else 0
    S=[]
    for d in range(n):
        if w[d]=='-' and cnt[d]==2:
            t1 = d+1<n and w[d+1]=='+'; p=u[d]
            S.append((p-5,p-1,1) if t1 else (p+1,p+1,2))
    S.sort()
    # 連続する区間の列を全部（窓の和集合がつながっているもの）
    for i in range(len(S)):
        lo,hi=S[i][0],S[i][1]; k1=k2=0
        for j in range(i,len(S)):
            if S[j][0]>hi+1: break
            hi=max(hi,S[j][1]); 
            if S[j][2]==1: k1+=1
            else: k2+=1
            if k1+k2<2: continue
            # 和集合に収まるが列に入っていない送り手も数える（Hall の区間 [lo,hi]）
            need=sum(1 for a,b,_ in S if a>=lo and b<=hi)
            sl=sum(c(h) for h in range(lo,hi+1))-2*need
            key=(min(k1,4),min(k2,3))
            if sl<best.get(key,10**9): best[key]=sl; ex[key]=(f,len(w),lo,hi,[c(h) for h in range(lo,hi+1)])
for k in sorted(best): print(k,best[k],ex[k])
