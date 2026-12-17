import glob, collections
from prof import prof
seen=set(); st=collections.Counter(); ex={}
for f in glob.glob('*.txt'):
  for w in open(f).read().split():
    if set(w)-set('+-') or w in seen or len(w)>1200: continue
    seen.add(w); u,cnt,W,tab=prof(w); n=len(w)
    T1=set();T2=set()
    for d in range(n):
        if w[d]=='-' and cnt[d]==2: (T1 if d+1<n and w[d+1]=='+' else T2).add(u[d])
    c=lambda h:(4*tab[h][0]+tab[h][1] if h in tab else 0)
    for x in T1:
        if x+3 in T1 and not any(x-7<=q<=x+3 for q in T2):
            a=sum(c(h) for h in range(x-5,x-2)); m=c(x-2)+c(x-1); b=sum(c(h) for h in range(x,x+3))
            k=(min(b,6),min(a+m,9),min(a+m+b,12)); st[k]+=1; ex.setdefault(k,(f,len(w),x,[c(h) for h in range(x-6,x+4)],sorted(t-x for t in T1 if x-6<=t<=x+6)))
for k in sorted(st): print('b',k[0],'a+m',k[1],'計',k[2],'件',st[k],ex[k])
