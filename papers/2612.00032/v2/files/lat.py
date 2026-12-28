"""Cubical lattices: plaquettes, boundaries, and the test for a lift.
A plaquette is (x,i,j) with i<j: the unit square at the site x spanned by the directions i and j.
A link is (x,i). L[k]=0 means that direction k is open, L[k]=n>0 that it is periodic with period n."""
from collections import defaultdict
def shift(x,k,L,s=1):
    y=list(x);y[k]+=s
    if L[k]:y[k]%=L[k]
    return tuple(y)
def canon(x,L):
    return tuple(c%n if n else c for c,n in zip(x,L))
def bd(p,L):
    """integer boundary of the plaquette p with its standard orientation: {link: coefficient}"""
    x,i,j=p;x=canon(x,L);D=defaultdict(int)
    D[(x,i)]+=1;D[(shift(x,i,L),j)]+=1;D[(shift(x,j,L),i)]-=1;D[(x,j)]-=1
    return {e:c for e,c in D.items() if c}
def solve2(rows):
    """is the linear system over GF(2) solvable? rows = (bitmask of unknowns, right-hand side)"""
    piv={}
    for m,b in rows:
        while m:
            h=m.bit_length()-1
            if h in piv:pm,pb=piv[h];m^=pm;b^=pb
            else:piv[h]=(m,b);break
        else:
            if b:return False
    return True
def lift(S,L,loop=None):
    """Is there a choice of signs e_p=+-1 on S with sum_p e_p bd(p) = loop modulo 4?
    Writing e_p=1+2r_p this is sum_p r_p bd(p) = (loop - bd(S))/2 modulo 2. Raises if bd(S) != loop modulo 2."""
    S=[(canon(p[0],L),p[1],p[2]) for p in S];assert len(set(S))==len(S)
    T=defaultdict(int);M=defaultdict(int);loop=loop or {}
    for k,p in enumerate(S):
        for e,c in bd(p,L).items():
            T[e]+=c
            if c%2:M[e]^=1<<k
    E=set(T)|set(loop)
    for e in E:
        if (T[e]-loop.get(e,0))%2:raise ValueError("boundary of S is not the loop modulo 2")
    return solve2([(M[e],((loop.get(e,0)-T[e])//2)%2) for e in E])
def cube_faces(x,L):
    """the six plaquettes of the 3-cube at x (three-dimensional lattices)"""
    out=[]
    for i,j in((0,1),(0,2),(1,2)):
        k=3-i-j;out+=[(canon(x,L),i,j),(shift(x,k,L),i,j)]
    return out
def add_boundary(S,Q,L):
    """S + boundary of the set Q of cubes, modulo 2"""
    S={(canon(p[0],L),p[1],p[2]) for p in S}
    for c in Q:
        for p in cube_faces(c,L):S^={p}
    return S
def plane(L):
    return {((x,y,0),0,1) for x in range(L[0]) for y in range(L[1])}
def tube(L):
    """the set Q of cubes of Theorem 1 (needs L[2]>=3)"""
    return {(0,0,0),(0,0,1)}|{(1,0,z) for z in range(1,L[2])}
