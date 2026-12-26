"""Charge 1 in Z_4 is not the Z_2 loop at beta/2. Box of 2x2x2 cubes, free boundary, uniform coupling (exact dual sums over 4^8 and 2^8 spins),
and the smallest chain S = A + dQ (mod 2) that has no lift to Z_4 with the same boundary (test: linear algebra mod 2 on the support of S)."""
import itertools, numpy as np
CU=list(itertools.product((0,1),repeat=3))
def W(N,q,X,h):
    s=np.indices((N,)*8).reshape(8,-1);k=[CU.index(c) for c in CU];r=[]
    for on in(1,0):
        w=np.ones(s.shape[1])
        for i,c in enumerate(CU):
            w=w*h[s[i]]**3
            for a in range(3):
                if c[a]==0:
                    e=list(c);e[a]=1;j=CU.index(tuple(e));w=w*h[(s[j]-s[i]-(q if on and a==2 and c[:2] in X else 0))%N]
        r.append(w.sum())
    return r[0]/r[1]
def plaq():
    P={}
    s=lambda v,a:tuple(x+(i==a) for i,x in enumerate(v))
    for v in itertools.product(range(3),repeat=3):
        for a,b in((0,1),(1,2),(0,2)):
            if v[a]<2 and v[b]<2:P[v,a,b]={(v,a):1,(s(v,a),b):1,(s(v,b),a):-1,(v,b):-1}
    return P
def boundary_in(b,S,P):
    """is the mod-2 link set b the boundary of a set of plaquettes inside S?"""
    piv={};b=set(b)
    for p in S:
        x=set(P[p])
        while x:
            h=min(x)
            if h in piv:x=x^piv[h]
            else:piv[h]=x;break
    while b:
        h=min(b)
        if h not in piv:return False
        b=b^piv[h]
    return True
if __name__=="__main__":
    for b in(.5,1.,2.):
        t=np.tanh(b/2);h4=np.array([1,t,t*t,t]);h2=np.array([1,t])
        for X in([(0,0)],[(0,0),(0,1)],[(0,0),(0,1),(1,0)],[(0,0),(0,1),(1,0),(1,1)]):
            a,c,d=W(4,1,X,h4),W(2,1,X,h2),W(4,2,X,h4);print(f"beta={b} area {len(X)}: W1[Z4]={a:.12f} W1[Z2,beta/2]={c:.12f} ratio-1={a/c-1:+.3e} | W2[Z4]/W1[Z2]^2-1={d/c**2-1:+.1e}")
    P=plaq();cube={}
    for c in CU:
        cube[c]=set()
        for a,b,n in((0,1,2),(1,2,0),(0,2,1)):
            v=list(c);v[n]+=1;cube[c]^={(c,a,b),(tuple(v),a,b)}
    for X in([(0,0)],[(0,0),(0,1)],[(0,0),(0,1),(1,0)],[(0,0),(0,1),(1,0),(1,1)]):
        A={((x,y,1),0,1) for x,y in X};l={}
        for p in A:
            for e,s in P[p].items():l[e]=l.get(e,0)+s
        bad=[]
        for r in range(9):
            for Q in itertools.combinations(CU,r):
                S=set(A)
                for c in Q:S^=cube[c]
                B={e:-s for e,s in l.items()}
                for p in S:
                    for e,s in P[p].items():B[e]=B.get(e,0)+s
                assert all(x%2==0 for x in B.values())
                if not boundary_in([e for e,x in B.items() if (x//2)%2],S,P):bad.append(sorted(S))
        m=min(bad,key=len) if bad else [];print("loop around",len(X),"cells: spanning chains 256, without a lift",len(bad),", smallest area",len(m),m if len(m)<13 else "")
