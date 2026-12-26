"""Proposition 7: leading strong-coupling coefficient of Delta=log[W(C+i+j)W(C)/(W(C+i)W(C+j))] in x=beta/2, for charge q in Z_N, isotropic Wilson
action, plane with 2 to 4 cells, one layer of cubes on each side, free boundary, 80-digit arithmetic. Predicted: Delta = c x^m (1+O(x)),
m=min(|dP|+2|P\\A'|), c=c0*sum_{P in M} (kappa/r)^|P&A'| r^|P\\A'|, (c0,kappa)=(2,q) for q<N/2 and (4,q/2) for q=N/2; r = plane coupling / other coupling."""
import itertools,mpmath as mp,numpy as np
mp.mp.dps=80
def u(N,b):
    w=[mp.exp(b*(mp.cos(2*mp.pi*f/N)-1)) for f in range(N)]
    h=[mp.fsum(w[f]*mp.cos(2*mp.pi*s*f/N) for f in range(N)) for s in range(N)];return np.array([x/h[0] for x in h],dtype=object)
nb=lambda a,b:abs(a[0]-b[0])+abs(a[1]-b[1])==1
def Z(N,q,cells,X,h,hp):
    n=len(cells);ix=np.indices((N,)*n);v=np.ones((N,)*n,dtype=object)
    for i,c in enumerate(cells):
        v=v*h[ix[i]]**(5-sum(nb(c,d) for d in cells))                    # top and the lateral faces on the boundary of the box
        for j in range(i):
            if nb(c,cells[j]):v=v*h[(ix[i]-ix[j])%N]
    r=v
    for i,c in enumerate(cells):
        K=np.array([[hp[(a-b-(q if c in X else 0))%N] for b in range(N)] for a in range(N)],dtype=object);r=np.moveaxis(np.tensordot(K,r,(1,i)),0,i)
    return (r*v).sum()
def predicted(N,q,cells,C,i,j,r):
    A=C|{i,j};best={};rest=[c for c in cells if c not in(i,j)]
    for k in range(len(rest)+1):
        for s in itertools.combinations(rest,k):
            P=set(s)|{i,j};st=[i];seen={i}
            while st:
                a=st.pop()
                for b in P-seen:
                    if nb(a,b):seen.add(b);st.append(b)
            if seen==P:best.setdefault(sum(4-sum(nb(a,b) for b in P) for a in P)+2*len(P-A),[]).append((len(P&A),len(P-A)))
    m=min(best);k=mp.mpf(q)/(1+(2*q==N));return m,2*(1+(2*q==N))*mp.fsum((k/r)**a*r**b for a,b in best[m])
P2=[(0,0),(1,0)];P3=P2+[(2,0)];Q=P2+[(0,1),(1,1)]
T=[(P2,set(),(0,0),(1,0)),(P3,{(1,0)},(0,0),(2,0)),(P3,set(),(0,0),(2,0)),(Q,set(),(0,0),(1,1)),(Q,{(1,0)},(0,0),(1,1)),(Q,{(1,0),(0,1)},(0,0),(1,1))]
for r,charges in((mp.mpf(1),((3,1),(4,2),(5,2),(6,2),(6,3),(7,3),(8,4))),(mp.mpf(1)/3,((6,3),))):
    for N,q in charges:
        for cells,C,i,j in T:
            if N**len(cells)>1300:continue
            m,c=predicted(N,q,cells,C,i,j,r);o=[]
            for b in(mp.mpf(1)/500,mp.mpf(1)/5000):
                h,hp=u(N,b),u(N,b*r);z=[Z(N,q,cells,X,h,hp) for X in(C|{i,j},C,C|{i},C|{j})];o.append(mp.log(z[0]*z[1]/z[2]/z[3])/(b/2)**m)
            print(f"Z{N} q={q} r={mp.nstr(r,4)} plane of {len(cells)} cells, |C|={len(C)}: m={m} predicted c={mp.nstr(c,7)}  Delta/x^m at beta=1/500, 1/5000: {mp.nstr(o[0],7)}, {mp.nstr(o[1],7)}  {'ok' if abs(o[1]/c-1)<1e-3 else 'MISMATCH'}",flush=True)
