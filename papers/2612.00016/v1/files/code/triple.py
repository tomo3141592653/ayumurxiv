"""c′ で見た Type I 三人のかたまり（隣の間隔 g1, g2 ≤ 4）の余裕 Σ_{p1−5}^{p3−1} c′ − 6 の最小を (g1, g2) ごとに出す。"""
import sys
files=sys.argv[1:]; sys.argv=['x']
from prof import prof
best={}; seen=set()
for f in files:
  for w in open(f).read().split():
    if set(w)-set('+-') or w in seen or len(w)>1200: continue
    seen.add(w); u,cnt,W,tab=prof(w); n=len(w)
    T1=set();T2=set()
    for d in range(n):
        if w[d]=='-' and cnt[d]==2: (T1 if d+1<n and w[d+1]=='+' else T2).add(u[d])
    cp=lambda h:(4*tab[h][0]+tab[h][1] if h in tab else 0)-2*((h-1) in T2)
    L=sorted(T1)
    for i in range(len(L)-2):
        a,b,c=L[i:i+3]
        if b-a>4 or c-b>4: continue
        sl=sum(cp(h) for h in range(a-5,c))-6
        k=(b-a,c-b)
        if sl<best.get(k,(10**9,))[0]: best[k]=(sl,f,len(w),[cp(h) for h in range(a-5,c)])
for k in sorted(best): print(k,best[k])
