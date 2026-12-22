"""(B₃) Case A の (★) の実例を出す: 高さ x−5..x+2 の下りを時刻・払われ方つきで並べる。"""
import glob
from prof import prof
seen=set()
for f in glob.glob('*.txt'):
  for w in open(f).read().split():
    if set(w)-set('+-') or w in seen or len(w)>1200: continue
    seen.add(w); u,cnt,W,tab=prof(w); n=len(w)
    P=[0]
    for t in range(n): P.append(P[-1]+u[t])
    T1={};T2=set()
    for d in range(n):
        if w[d]=='-' and cnt[d]==2:
            if d+1<n and w[d+1]=='+': T1[u[d]]=d
            else: T2.add(u[d])
    def wit(t,h): return next((s for s in range(t) if u[s]==h and P[t]-P[s]-(t-s)*h==-1),None)
    for x,dx in T1.items():
        y=x+3
        if y not in T1 or any(x-7<=q<=x+3 for q in T2): continue
        dy=T1[y]; sy=wit(dy+1,y-2)
        if sy<=dx: continue
        Wd=[d for d in range(sy,dy+1) if w[d]=='-' and u[d]<=x+1]
        if max([x+2-u[d] for d in Wd],default=0)!=2: continue
        if sum(1 for d in Wd if u[d]==x)!=1: continue
        e0=[d for d in Wd if u[d]==x+1 and u[d+2]==x-1]
        if not e0: continue
        e0=e0[0]
        if cnt[e0]!=1: continue
        r=e0+3; ww=wit(r,x-1)
        if ww is None or ww>dx: continue
        if any(w[d]=='-' and u[d]==x and dx<d<e0 for d in range(n)): continue
        print(f,len(w),"x",x,"d_x",dx,"s_y",sy,"e0",e0,"w",ww,"d_y",dy)
        print(" 高さ(x基準) 時刻 w..d_y:", ' '.join(str(u[t]-x) for t in range(ww,dy+2)))
        for d in range(n):
            if w[d]=='-' and x-5<=u[d]<=x+2 and cnt[d]<2: print("  下り",d,"高さ",u[d]-x,"払い",cnt[d], "d_x前" if d<=dx else "後")
