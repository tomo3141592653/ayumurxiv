"""語から T1/T2 と c, c′ を出し、x, x+1 ∈ T1 の組ごとに Σ_{x−5}^{x} c′ と近くの Type II を表示する。"""
import sys
def analyse(w):
    n=len(w);u=[0];P=[0]
    for ch in w: P.append(P[-1]+u[-1]); u.append(u[-1]+(1 if ch=='+' else -1))
    cnt=[0]*n
    for t in range(n):
        if w[t]!='+':continue
        q=u[t];h=q-1
        smin=next((s for s in range(t) if u[s]==h and P[t]-P[s]-(t-s)*h==-1),None)
        if smin is None:continue
        a=next((d for d in range(t-1,-1,-1) if w[d]=='-' and u[d]==q+1),None)
        if a is not None: cnt[a]+=1;continue
        b=next(d for d in range(smin,t) if w[d]=='-' and u[d]==q-1); cnt[b]+=1
    c={};T1=set();T2=set();D2t={}
    for d in range(n):
        if w[d]!='-':continue
        h=u[d]; c.setdefault(h,0)
        if cnt[d]==0: c[h]+=4
        elif cnt[d]==1: c[h]+=1
        else:
            D2t[h]=d
            (T1 if d+1<n and w[d+1]=='+' else T2).add(h)
    cp=lambda h: c.get(h,0)-2*((h-1) in T2)
    for x in sorted(T1):
        if x+1 in T1:
            s=sum(cp(h) for h in range(x-5,x+1))
            print('x',x,'Σc′',s,'x−1∈T1',(x-1) in T1,'T2 near',sorted(q-x for q in T2 if x-7<=q<=x+1),'c′',[cp(h) for h in range(x-5,x+1)])
for w in sys.argv[1:]: analyse(w)
