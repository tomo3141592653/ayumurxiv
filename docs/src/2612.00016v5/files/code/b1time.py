"""隣の組 (x, x+1)（Type II なし、主順序 d_x < τ < d_{x+1}）で、d_x までの下りが [x−5,x−1] に払う単位 E と、
d_x より後の下りが [x−5,x] に払う単位 L の分かれ方。E ≥ 4（I1 の時刻局在）と L の最小を見る。"""
import glob, collections
from prof import prof
seen=set(); tab2=collections.Counter(); exm={}
for f in glob.glob('*.txt'):
  for w in open(f).read().split():
    if set(w)-set('+-') or w in seen or len(w)>1200: continue
    seen.add(w); u,cnt,W,tab=prof(w); n=len(w)
    T1={};T2=set()
    for d in range(n):
        if w[d]=='-' and cnt[d]==2:
            if d+1<n and w[d+1]=='+': T1[u[d]]=d
            else: T2.add(u[d])
    first={}
    for t in range(n+1): first.setdefault(u[t],t)
    val=lambda d:4 if cnt[d]==0 else (1 if cnt[d]==1 else 0)
    downs=[d for d in range(n) if w[d]=='-']
    for x,dx in T1.items():
        if x+1 not in T1 or any(x-7<=q<=x+1 for q in T2): continue
        dy=T1[x+1]; tau=first.get(x+2,10**9)-1
        if not (dx<tau<dy): continue
        E=sum(val(d) for d in downs if d<=dx and x-5<=u[d]<=x-1)
        L=sum(val(d) for d in downs if d>dx and x-5<=u[d]<=x)
        tab2[(E,L)]+=1
        k=E+L
        if (E,L) not in exm or len(w)<len(exm[(E,L)][0]): exm[(E,L)]=(w,x)
best=collections.defaultdict(lambda:99)
for (E,L),c in tab2.items(): best[E]=min(best[E],L)
print("E -> min L:",dict(sorted(best.items())))
print("min E+L:",min(E+L for E,L in tab2))
print("min L:",min(L for E,L in tab2), " (E,L) with E+L<=12:",sorted((k,v) for k,v in tab2.items() if sum(k)<=12))
