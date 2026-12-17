"""重みつき (Block′): p ∈ T₁ を群の始まりとし、G = T₁ ∩ [p, t]（t ≤ p+SPAN の前置き）、塊 U = [p−5, max G − 1]。
左の群の最上位 r = max T₁ ∩ [p−4, p−1] があれば h ≤ r−1 は重み 1/2、G が満杯（t = p+SPAN）で次の始まり s′ = min T₁ ∩ [p+SPAN+1, ∞) が s′−5 ≤ max G − 1 なら h ≥ s′−5 も重み 1/2、ほかは重み 1。
Σ_U c′·重み − 2|G| の最小を形ごとに出す。 python3 blockw.py [--span 3|4] ファイル ..."""
import sys
args=sys.argv[1:]; SPAN=3
if args[:1]==['--span']: SPAN=int(args[1]); args=args[2:]
sys.argv=['x']
from prof import prof
mn={}; seen=set()
for f in args:
  for w in open(f).read().split():
    if set(w)-set('+-') or w in seen or len(w)>1200: continue
    seen.add(w); u,cnt,W,tab=prof(w); n=len(w)
    T1=set();T2=set()
    for d in range(n):
        if w[d]=='-' and cnt[d]==2: (T1 if d+1<n and w[d+1]=='+' else T2).add(u[d])
    cp=lambda h:(4*tab[h][0]+tab[h][1] if h in tab else 0)-2*((h-1) in T2)
    L=sorted(T1)
    for p in L:
        left=[q for q in L if p-4<=q<=p-1]; r=max(left) if left else None
        Gfull=[q for q in L if p<=q<=p+SPAN]
        nxt=[q for q in L if q>p+SPAN]; s2=min(nxt) if nxt else None
        for m in range(1,len(Gfull)+1):
            G=Gfull[:m]; full=(m==len(Gfull))
            tot=0.0
            for h in range(p-5,G[-1]):
                wgt=1.0
                if r is not None and h<=r-1: wgt=0.5
                if full and s2 is not None and h>=s2-5: wgt=0.5
                tot+=cp(h)*wgt
            v=tot-2*len(G)
            key=(tuple(q-p for q in G),'左' if r is not None else '',
                 '右' if (full and s2 is not None and s2-5<=G[-1]-1) else '')
            if v<mn.get(key,(99,))[0]: mn[key]=(v,f,len(w),[cp(h) for h in range(p-5,G[-1])])
for k in sorted(mn,key=lambda k:(len(k[0]),k)): print(k,mn[k])
