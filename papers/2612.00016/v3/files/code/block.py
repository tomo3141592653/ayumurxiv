"""(Block) p ∈ T₁、G = T₁ ∩ [p, t]（t ≤ p+4）について Σ_{p−5}^{max G − 1} c′ − 4|G| の最小を、G の形（p からのずれ）ごとに。"""
import sys
files=sys.argv[1:]; sys.argv=['x']
from prof import prof
mn={}; seen=set()
for f in files:
  for w in open(f).read().split():
    if set(w)-set('+-') or w in seen or len(w)>1200: continue
    seen.add(w); u,cnt,W,tab=prof(w); n=len(w)
    T1=set();T2=set()
    for d in range(n):
        if w[d]=='-' and cnt[d]==2: (T1 if d+1<n and w[d+1]=='+' else T2).add(u[d])
    cp=lambda h:(4*tab[h][0]+tab[h][1] if h in tab else 0)-2*((h-1) in T2)
    for p in T1:
        G=[q for q in sorted(T1) if p<=q<=p+4]
        for m in range(1,len(G)+1):
            g=G[:m]
            v=sum(cp(x) for x in range(p-5,g[-1]))-4*m
            key=tuple(q-p for q in g)
            if v<mn.get(key,(99,))[0]: mn[key]=(v,f,len(w),[cp(x) for x in range(p-5,g[-1])])
for k in sorted(mn,key=lambda k:(len(k),k)): print(k,mn[k])
