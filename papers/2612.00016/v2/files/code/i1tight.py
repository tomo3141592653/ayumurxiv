"""(I1) の和 Σ_{p−5}^{p−1} c′ が 4 か 5 の例について、高さ p−5..p の (D₀,D₁,D₂)・型と、W_p（d_p+1 の最も早い証人窓）の歩みを出す。形ごとに 1 例。"""
import sys
files=sys.argv[1:]; sys.argv=['x']
from prof import prof
seen=set(); shapes={}
for f in files:
  for w in open(f).read().split():
    if set(w)-set('+-') or w in seen or len(w)>1200: continue
    seen.add(w); u,cnt,W,tab=prof(w); n=len(w); P=[0]
    for i in range(n): P.append(P[-1]+u[i])
    T1={};T2=set()
    for d in range(n):
        if w[d]=='-' and cnt[d]==2:
            if d+1<n and w[d+1]=='+': T1[u[d]]=d
            else: T2.add(u[d])
    c=lambda h:(4*tab[h][0]+tab[h][1] if h in tab else 0)
    cp=lambda h:c(h)-2*((h-1) in T2)
    for p,d in T1.items():
        s=sum(cp(h) for h in range(p-5,p))
        if s>5: continue
        key=tuple(cp(h) for h in range(p-5,p))
        if key in shapes: continue
        t=d+1; hh=u[t]-1
        ss=[x for x in range(t) if u[x]==hh and P[t]-P[x]-(t-x)*hh==-1]
        s0=ss[0]
        shapes[key]=(f,len(w),p,[tuple(tab[h]) if h in tab else (0,0,0) for h in range(p-5,p+1)],'T2',sorted(x-p for x in T2 if p-7<=x<=p),'W_p 相対高さ',[u[x]-p for x in range(s0,d+1)])
for k,v in sorted(shapes.items()): print(k,v)
