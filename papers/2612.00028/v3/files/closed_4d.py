"""Four dimensions: Z_4 at beta is not Z_2 x Z_2 at beta/2. S is a closed set of 24 plaquettes in the 2x2x1x1 box that has no lift to a
closed Z_4 chain. The coupling is zero outside S, and the theory on S is summed directly over LINK variables (positive weights; no surface
expansion, no duality) by eliminating one link at a time. Expected: 1+t^48 for Z_4 and (1+t^24)^2 for Z_2 x Z_2, t=tanh(beta/2)."""
import random,sys,numpy as np,itertools
src=open('lift_check.py').read().split('random.seed(1)')[0];exec(src)
P,ne=cx((2,2,1,1),(0,)*4);K=ker(P);random.seed(1);best=None
for _ in range(20000):
    m=random.getrandbits(len(K));t=0
    for i in range(len(K)):
        if m>>i&1:t^=K[i]
    S=[i for i in range(len(P)) if t>>i&1]
    if bad(S,P) and (best is None or len(S)<len(best)):best=S
    if _>4000 and best:break
def shrink(S):
    s=set(S);imp=True
    while imp:
        imp=False
        for a,b in itertools.combinations_with_replacement(range(len(K)),2):
            u=set(s)
            for k in{a,b}:u^={i for i in range(len(P)) if K[k]>>i&1}
            if u and len(u)<len(s) and bad(sorted(u),P):s=u;imp=True
    return sorted(s)
S=shrink(best);print("area of S",len(S))
E=sorted({e for i in S for e in P[i]});deg={e:sum(e in P[i] for i in S) for e in E};print("links",len(E),"plaquettes per link",sorted(set(deg.values())))
def Z(N,b):
    w=np.exp(b*(np.cos(2*np.pi*np.arange(N)/N)-1))
    F=[]
    for i in S:
        es=list(P[i]);g=np.indices((N,)*len(es));F.append((es,w[sum(P[i][e]*x for e,x in zip(es,g))%N]))
    lg=0;left=set(E);mx=0
    while left:
        def sz(e):
            return len(set().union(*[f[0] for f in F if e in f[0]]))
        e=min(left,key=sz);left.discard(e);T=[f for f in F if e in f[0]];F=[f for f in F if e not in f[0]]
        vs=sorted(set().union(*[f[0] for f in T]));mx=max(mx,len(vs));ix={v:k for k,v in enumerate(vs)}
        A=np.ones((N,)*len(vs))
        for es,a in T:
            o=sorted(range(len(es)),key=lambda k:ix[es[k]]);a=a.transpose(o);sh=[1]*len(vs)
            for k in o:sh[ix[es[k]]]=N
            A=A*a.reshape(sh)
        A=A.sum(ix[e])/N;c=A.max();lg+=np.log(c);F.append(([v for v in vs if v!=e],A/c))
    return lg+sum(np.log(float(f[1])) for f in F),mx
for b in(1.,2.,4.,6.):
    t=np.tanh(b/2);a,m=Z(4,b);c,_=Z(2,b/2);n=len(S);h4=np.log((1+2*np.exp(-b)+np.exp(-2*b))/4);print(f"beta={b}: Z4/hat^n={np.exp(a-n*h4):.12f}  (Z2)^2/hat^2n={np.exp(2*c-n*h4):.12f}  1+t^2n={1+t**(2*n):.12f} (1+t^n)^2={(1+t**n)**2:.12f}")
