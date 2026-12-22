"""(P3) の例（x, x+3 ∈ T₁、Type II なし）で、W_x と W_{x+3} の時間の位置、f_{x+1}, f_{x+2}, d_x, d_{x+3}、
W_{x+3} の中の x 以下の下りの数、b = Σ_{x}^{x+2} c を並べる。"""
import glob
from prof import prof
def win(w,u,P,t):
    q=u[t];h=q-1
    return next((s for s in range(t) if u[s]==h and P[t]-P[s]-(t-s)*h==-1),None)
seen=set(); rows=[]
for f in glob.glob('*.txt'):
  for w in open(f).read().split():
    if set(w)-set('+-') or w in seen or len(w)>1200: continue
    seen.add(w); u,cnt,W,tab=prof(w); n=len(w)
    P=[0]
    for i in range(n): P.append(P[-1]+u[i])
    T1={};T2=set()
    for d in range(n):
        if w[d]=='-' and cnt[d]==2:
            if d+1<n and w[d+1]=='+': T1[u[d]]=d
            else: T2.add(u[d])
    c=lambda h:(4*tab[h][0]+tab[h][1] if h in tab else 0)
    first={}
    for t in range(n+1): first.setdefault(u[t],t)
    for x in T1:
        y=x+3
        if y in T1 and not any(x-7<=q<=y for q in T2):
            dx,dy=T1[x],T1[y]; sx=win(w,u,P,dx+1); sy=win(w,u,P,dy+1)
            low=[(u[d]-x) for d in range(sy,dy) if w[d]=='-' and u[d]<=x]
            a=sum(c(h) for h in range(x-5,x-2)); m=c(x-2)+c(x-1); b=sum(c(h) for h in range(x,x+3))
            rows.append((a+m+b,b,a,m,'sx',sx,'dx',dx,'f2',first.get(x+2),'sy',sy,'dy',dy,'Wyの下り(x基準)',low,f,len(w)))
rows.sort()
for r in rows[:25]: print(r)
