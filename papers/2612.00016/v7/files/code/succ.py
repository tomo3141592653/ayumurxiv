"""後継の補題の確認: (S1) p, p+1 ∈ T₁ ⇒ c′(p−1) の最小、(S2) p, p+2 ∈ T₁, p+1 ∉ T₁ ⇒ c′(p−1)+c′(p) の最小。"""
import sys
files=sys.argv[1:]; sys.argv=['x']
from prof import prof
s1=(99,);s2=(99,);seen=set()
for f in files:
  for w in open(f).read().split():
    if set(w)-set('+-') or w in seen or len(w)>1200: continue
    seen.add(w); u,cnt,W,tab=prof(w); n=len(w)
    T1=set();T2=set()
    for d in range(n):
        if w[d]=='-' and cnt[d]==2: (T1 if d+1<n and w[d+1]=='+' else T2).add(u[d])
    cp=lambda h:(4*tab[h][0]+tab[h][1] if h in tab else 0)-2*((h-1) in T2)
    for p in T1:
        if p+1 in T1:
            v=cp(p-1)
            if v<s1[0]: s1=(v,f,len(w),p,[cp(h) for h in range(p-5,p+2)])
        if p+2 in T1 and p+1 not in T1:
            v=cp(p-1)+cp(p)
            if v<s2[0]: s2=(v,f,len(w),p,[cp(h) for h in range(p-5,p+3)])
print('S1',s1); print('S2',s2)
