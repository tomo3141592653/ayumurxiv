"""差 4 の組 (x, x+4)（Type II なし）で、f_{x+2} より前の下りが [x−5, x−1] に払う c と、f_{x+2} 以後の下りが [x−1, x+3] に払う c の最小。
単独 x の時刻 f_{x+2} より前だけでの [x−5, x−1] の c、単独 y の f_{y−2} 以後だけでの [y−5, y−1] の c も（時間の局在した I1）。"""
import glob
from prof import prof
seen=set(); mn={}
for f in glob.glob('*.txt'):
  for w in open(f).read().split():
    if set(w)-set('+-') or w in seen or len(w)>1200: continue
    seen.add(w); u,cnt,W,tab=prof(w); n=len(w)
    T1=set();T2=set()
    for d in range(n):
        if w[d]=='-' and cnt[d]==2: (T1 if d+1<n and w[d+1]=='+' else T2).add(u[d])
    first={}
    for t in range(n+1): first.setdefault(u[t],t)
    val=lambda d:4 if cnt[d]==0 else (1 if cnt[d]==1 else 0)
    downs=[d for d in range(n) if w[d]=='-']
    for x in T1:
        if any(x-7<=q<=x+4 for q in T2): continue
        F=first.get(x+2)
        if F is None: continue
        bef=sum(val(d) for d in downs if d<F and x-5<=u[d]<=x-1)
        k=('単独 x: f_{x+2} より前の [x−5,x−1]',); mn[k]=min(mn.get(k,99),bef)
        y=x
        G=first.get(y-2)
        aft=sum(val(d) for d in downs if d>=G and y-5<=u[d]<=y-1)
        k=('単独 y: f_{y−2} 以後の [y−5,y−1]',); mn[k]=min(mn.get(k,99),aft)
        if x+4 in T1 and not any(x-7<=q<=x+4 for q in T2):
            tot=bef+sum(val(d) for d in downs if d>=F and x-1<=u[d]<=x+3)
            k=('組: 前の[x−5,x−1] + 後の[x−1,x+3]',); mn[k]=min(mn.get(k,99),tot)
for k,v in mn.items(): print(k[0],v)
