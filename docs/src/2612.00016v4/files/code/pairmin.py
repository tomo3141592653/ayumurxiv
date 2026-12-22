import glob
from prof import prof
seen=set(); mn={}; ex={}
for f in glob.glob('*.txt'):
  for w in open(f).read().split():
    if set(w)-set('+-') or w in seen or len(w)>1200: continue
    seen.add(w); u,cnt,W,tab=prof(w); n=len(w)
    T1=set();T2=set()
    for d in range(n):
        if w[d]=='-' and cnt[d]==2: (T1 if d+1<n and w[d+1]=='+' else T2).add(u[d])
    c=lambda h:(4*tab[h][0]+tab[h][1] if h in tab else 0)
    for x in T1:
        for g in (1,2,3,4):
            if x+g in T1:
                t2=any(x-7<=q<=x+g for q in T2)
                v=sum(c(h) for h in range(x-5,x+g))
                k=(g,t2)
                if v<mn.get(k,10**9): mn[k]=v; ex[k]=(f,len(w),x,[c(h) for h in range(x-6,x+g+1)])
        if x+1 in T1 and x+2 in T1:
            t2=any(x-7<=q<=x+2 for q in T2); v=sum(c(h) for h in range(x-5,x+2)); k=('run3',t2)
            if v<mn.get(k,10**9): mn[k]=v; ex[k]=(f,len(w),x,[c(h) for h in range(x-6,x+3)])
for k in sorted(mn,key=str): print(k,mn[k],ex[k])
