# definition-level recomputation (python, independent of indep.cpp): (1) sums per Q for g=0; (2) shortest word where the literal bound
# p+3m0+[D2=0 certain] at x-5 exceeds the true c'(x-5) with x-6 not in T_2
import sys,itertools
from collections import defaultdict
def ana(w):
    n=len(w);u=[0]
    for c in w:u.append(u[-1]+(1 if c=='+' else -1))
    ch=defaultdict(int)
    for t in range(n):
        if w[t]!='+':continue
        q=u[t];s=0;ws=[]
        for i in range(t-1,-1,-1):
            s+=u[i]-(q-1)
            if u[i]==q-1 and s==-1: ws.append(i)
        if not ws:continue
        d=[i for i in range(t) if w[i]=='-' and u[i]==q+1]
        if d: ch[d[-1]]|=1
        else: ch[next(i for i in range(ws[-1],t) if w[i]=='-' and u[i]==q-1)]|=2
    c=defaultdict(int);T1={};T2={}
    for t in range(n):
        if w[t]=='-':
            c[u[t]]+={0:4,1:1,2:1,3:0}[ch[t]]
            if ch[t]==3:(T1 if w[t+1]=='+' else T2)[u[t]]=t
    return u,ch,c,T1,T2
def up(w):
    u=m=0
    for c in w:
        u+=1 if c=='+' else -1;m=max(m,u)
    return w+'+'*(m+12-u)
if __name__=='__main__':
    best={};mn={}
    for f in sys.argv[1:]:
        for l in open(f):
            w0=l.split('\t')[-1].strip()
            if set(w0)-set('+-') or not w0:continue
            w=up(w0);u,ch,c,T1,T2=ana(w)
            cp=lambda h:c.get(h,0)-2*(h-1 in T2)
            for x in T1:
                S=sum(cp(h) for h in range(x-5,x));Q=tuple(q-x for q in sorted(T2) if x-6<=q<x)
                if S<mn.get(Q,(99,))[0]:mn[Q]=(S,x,w0)
                if x-6 in T2: continue
                h=x-5;hi=-10**9;p=m0=0
                for t in range(T1[x]):
                    if w[t]=='-' and u[t]==h:
                        p+=hi>h; m0+=ch[t]==0
                    hi=max(hi,u[t])
                b=p+3*m0
                if b>cp(h):
                    T=max(cp(h),b)-cp(h)+S
                    if S not in best or len(w0)<len(best[S][-1]): best[S]=(cp(h),b,Q,x,w0)
    for S in sorted(best)[:6]:print('sum',S,"true c'(x-5)=%d literal=%d Q=%s x=%d %s"%best[S])
    print('g=0 minima');[print(v[0],Q,v[1],v[2]) for Q,v in sorted(mn.items(),key=lambda z:z[1][0])[:14]]
