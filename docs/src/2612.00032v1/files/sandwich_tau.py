"""Theorem 3, the explicit lift. For a set Q of cubes that contains no cube of O, let f = 1 - 1_Q above the plane and
f = 1_Q below (exterior: 1 above the level of the plane, 0 below), and tau(p) = f(positive side) - f(negative side),
minus 1 on the cells of the plane outside A. Check: tau = +-1 exactly on S = A + boundary(Q), 0 elsewhere, and the
integer boundary of tau is the loop.   usage: sandwich_tau.py nx ny hu hd"""
import sys,itertools
from box import *
nx,ny,hu,hd=map(int,sys.argv[1:5]);B=Box(nx,ny,hu,hd);n=len(B.cubes);tested=0;bad=0
def f(c,p,Q,pos):
    if c is None:
        k=3-p[1]-p[2]
        if k==2:z=p[0][2] if pos else p[0][2]-1      # layer of the exterior cell next to a horizontal plaquette
        else:z=p[0][2]                              # vertical plaquette: the layer it lies in
        return 1 if z>=0 else 0
    return (1-(c in Q)) if c[2]>=0 else int(c in Q)
for m in range(1,1<<len(B.cells)):
    A=[c for k,c in enumerate(B.cells) if m>>k&1]
    if not B.no_holes(A):continue
    O=set(B.outer(A));free=[c for c in B.cubes if c not in O];loop=B.loop(A);Aset=set(A)
    for bits in range(1<<len(free)):
        Q={c for k,c in enumerate(free) if bits>>k&1};S=add_boundary({((x,y,0),0,1) for x,y in A},Q,L0);tau={};T={}
        for p,(a,c) in B.side.items():
            k=3-p[1]-p[2];s=(1,-1,1)[k]             # with the standard orientation the normal of (x,0,2) is -y
            v=s*(f(c,p,Q,True)-f(a,p,Q,False))
            if k==2 and p[0][2]==0 and (p[0][0],p[0][1]) not in Aset:v-=1
            if v:tau[p]=v
        ok=set(tau)==S and all(abs(v)==1 for v in tau.values())
        for p,v in tau.items():
            for e,c in bd(p,L0).items():T[e]=T.get(e,0)+v*c
        ok&={e:c for e,c in T.items() if c}==loop
        tested+=1;bad+=not ok
print("box",B.dim,"pairs (A,Q) tested:",tested,"failures:",bad)
