"""差 3 の組の Case A（s_y > d_x）で、W_y の x+1 より下の深さ M・x からの一歩の谷の数 k・x+1 からの入りの数 N0、
e0（深さ 2 の谷の入り）の払われ方、A なら証人 w と d_x の前後、(d_x, e0) に x からの下りがあるか、を数え、d_x 以前の単位の最小を出す。"""
import glob, collections
from prof import prof
seen=set(); res=collections.defaultdict(lambda:[0,99,99])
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
    val=lambda d:4 if cnt[d]==0 else (1 if cnt[d]==1 else 0)
    downs=[d for d in range(n) if w[d]=='-']
    def wit(t,h): return next(s for s in range(t) if u[s]==h and P[t]-P[s]-(t-s)*h==-1)
    for x,dx in T1.items():
        y=x+3
        if y not in T1 or any(x-7<=q<=x+3 for q in T2): continue
        dy=T1[y]; sy=wit(dy+1,y-2)
        if sy<=dx: continue
        Wd=[d for d in downs if sy<=d<=dy]
        M=max([x+1-u[d]+1 for d in Wd if u[d]<=x+1],default=0)
        N0=[d for d in Wd if u[d]==x+1]; k=sum(1 for d in Wd if u[d]==x)
        U=lambda a,b,lo,hi: sum(val(d) for d in downs if a<=d<b and lo<=u[d]<=hi)
        early=U(0,dx+1,x-5,x-1); tot=U(0,10**9,x-5,x+2)
        key=(M,k if M==2 else '-',len(N0) if M==2 else '-')
        extra='-'
        if M==2 and k==1:
            e0=next(d for d in N0 if u[d+1]==x and any(u[t]==x-1 for t in range(d+1, next(t for t in range(d+1,n+1) if u[t]==x+1))))
            r=next(t for t in range(e0+1,n) if u[t]==x and u[t+1]==x+1)
            if cnt[e0]==0: ch='無'
            else:
                ww=next((s for s in range(r) if u[s]==x-1 and P[r]-P[s]-(r-s)*(x-1)==-1),None)
                A=ww is not None
                ch=('A' if A else 'B')+('' if not A else ('w>d_x' if ww>dx else 'w<d_x'))
                if A and ww<dx: ch+=' x下り有' if any(w[d]=='-' and u[d]==x and dx<d<e0 for d in range(n)) else ' x下り無'
            extra=ch
        key=key+(extra,)
        r_=res[key]; r_[0]+=1; r_[1]=min(r_[1],early); r_[2]=min(r_[2],tot)
for k in sorted(res,key=str): print(k,"件",res[k][0],"d_x以前 min",res[k][1],"合計 min",res[k][2])
