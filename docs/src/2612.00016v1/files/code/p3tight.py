import glob
from prof import prof
seen=set(); out=[]
for f in glob.glob('*.txt'):
  for w in open(f).read().split():
    if set(w)-set('+-') or w in seen or len(w)>1200: continue
    seen.add(w); u,cnt,W,tab=prof(w); n=len(w)
    T1=set();T2=set()
    for d in range(n):
        if w[d]=='-' and cnt[d]==2: (T1 if d+1<n and w[d+1]=='+' else T2).add(u[d])
    c=lambda h:(4*tab[h][0]+tab[h][1] if h in tab else 0)
    for x in T1:
        if x+3 in T1 and not ({x+1,x+2,x+4}&T1) and not any(x-7<=q<=x+5 for q in T2):
            s=sum(c(h) for h in range(x-5,x+3))
            if s<=10: out.append((s,f,len(w),x,[c(h) for h in range(x-6,x+4)], sorted(t-x for t in T1 if x-8<=t<=x+8), w if len(w)<=120 else ''))
out.sort()
for o in out[:15]: print(o)
