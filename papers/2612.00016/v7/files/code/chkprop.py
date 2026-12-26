import glob
from prof import prof
seen=set(); n1=0; bad=[]
for f in glob.glob('*.txt'):
  for w in open(f).read().split():
    if set(w)-set('+-') or w in seen or len(w)>1200: continue
    seen.add(w); u,cnt,W,tab=prof(w); n=len(w)
    T1=set();T2=set()
    for d in range(n):
        if w[d]=='-' and cnt[d]==2: (T1 if d+1<n and w[d+1]=='+' else T2).add(u[d])
    c=lambda h:(4*tab[h][0]+tab[h][1] if h in tab else 0)
    cp=lambda h:c(h)-2*((h-1) in T2)
    first={}
    for t in range(n+1):
        first.setdefault(u[t],t)
    for q in T2:
        if cp(q+1)==0:
            n1+=1
            fq2=first.get(q+2,10**9)
            late=[d for d in range(n) if w[d]=='-' and u[d]==q+1 and d>=fq2]
            if late or (q+2) in T2 or ((q+1) in T2 and cp(q+2)<5): bad.append((f,len(w),q,late,(q+2) in T2,(q+1) in T2,cp(q+2)))
print('例',n1,'反する',len(bad),bad[:5])
