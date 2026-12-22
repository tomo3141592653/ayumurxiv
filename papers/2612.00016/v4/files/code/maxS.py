"""S(a,b) = Σ_{h=a}^{b} (2 t₁(h) − c′(h))、c′(h) = c(h) − 2·[h−1 が Type II] の最大と、t₁ = 1 かつ c′ ≤ 2 が続く最長の長さ。"""
import sys
files=sys.argv[1:]; sys.argv=['x']
from prof import prof
best=(-10**9,None); chain=(0,None); seen=set(); mincp=10**9
for f in files:
  for w in open(f).read().split():
    if set(w)-set('+-') or w in seen or len(w)>1200: continue
    seen.add(w); u,cnt,W,tab=prof(w); n=len(w)
    T1=set();T2=set()
    for d in range(n):
        if w[d]=='-' and cnt[d]==2: (T1 if d+1<n and w[d+1]=='+' else T2).add(u[d])
    lo=min(u);hi=max(u)
    cp={h:(4*tab[h][0]+tab[h][1] if h in tab else 0)-2*((h-1) in T2) for h in range(lo-1,hi+2)}
    mincp=min(mincp,min(cp.values()))
    d={h:2*(h in T1)-cp[h] for h in cp}
    hs=sorted(d)
    for i,a in enumerate(hs):
        s=0
        for b in hs[i:]:
            s+=d[b]
            if s>best[0]: best=(s,(f,len(w),a,b))
    run=0
    for h in hs:
        run = run+1 if (h in T1 and cp[h]<=2) else 0
        if run>chain[0]: chain=(run,(f,len(w),h))
print('max S',best,'最長の中立鎖',chain,'min c′',mincp)
