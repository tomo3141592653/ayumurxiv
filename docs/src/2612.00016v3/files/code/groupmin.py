"""群 G ⊂ [0, 6]（0 を含む）の各形について、x+G ⊂ T₁ のとき Σ_{x−5}^{x+max G−1} c′ の最小（他の T₁ はあってもよい、Type II あり）。"""
import glob, itertools, json
from prof import prof
shapes=[tuple([0]+list(r)) for k in range(1,4) for r in itertools.combinations(range(1,7),k)]
seen=set(); mn={}
for f in glob.glob('*.txt'):
  for w in open(f).read().split():
    if set(w)-set('+-') or w in seen or len(w)>1200: continue
    seen.add(w); u,cnt,W,tab=prof(w); n=len(w)
    T1=set();T2=set()
    for d in range(n):
        if w[d]=='-' and cnt[d]==2: (T1 if d+1<n and w[d+1]=='+' else T2).add(u[d])
    c=lambda h:(4*tab[h][0]+tab[h][1] if h in tab else 0)
    cp=lambda h:c(h)-2*((h-1) in T2)
    for x in T1:
        for G in shapes:
            if all(x+g in T1 for g in G):
                v=sum(cp(h) for h in range(x-5,x+max(G)))
                mn[G]=min(mn.get(G,999),v)
json.dump({str(k):v for k,v in mn.items()},open('groupmin.json','w'))
for G in sorted(mn,key=lambda g:(len(g),g)): print(G,mn[G])
