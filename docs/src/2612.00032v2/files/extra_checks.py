"""(1) Theorem 2(b), second construction: two planes z=0 and x=0 plus the boundary of the cubes (0,0,0),(-1,1,0):
        no lift, area L2(L1+L3)+4.
(2) Proposition 4: for a set A of plaquettes on the surface of a box (oriented outwards), every S = A + boundary(Q) has a lift
    with boundary = boundary of A.   (3) A loop around a single plaquette anywhere in a box: every S has a lift.
(4) C* boundary conditions, two-dimensional 2x2 lattice, direct sum over the link variables: Z4 = 1+t^8, Z2^2 = (1+t^4)^2."""
import itertools,random,numpy as np
from lat import *
from box import Box,L0
# (1)
bad=[]
for L in itertools.product(range(2,7),repeat=3):
    S=plane(L)^{((0,y,z),1,2) for y in range(L[1]) for z in range(L[2])}
    S=add_boundary(S,{(0,0,0),(L[0]-1,1,0)},L)
    if lift(S,L) or len(S)!=L[1]*(L[0]+L[2])+4:bad.append(L)
print("(1) two planes with two cubes: 125 lattices, failures",bad)
# (2),(3)
random.seed(3)
def chain_lift(S,loop):return lift(list(S),L0,loop)
for dim in((2,2,1,1),(3,2,1,1),(2,2,2,1)):
    B=Box(*dim);n=len(B.cubes);fm=[set(cube_faces(c,L0)) for c in B.cubes]
    surf=[p for p,(a,c) in B.side.items() if a is None or c is None];fails=0;tests=0
    for trial in range(40 if n<=8 else 12):
        A=[p for p in surf if random.random()<random.choice((.2,.5))]
        if not A:continue
        loop={}
        for p in A:
            out=1 if B.side[p][1] is None else -1           # outward orientation relative to the standard one
            k=3-p[1]-p[2];s=(1,-1,1)[k]*out
            for e,c in bd(p,L0).items():loop[e]=loop.get(e,0)+s*c
        loop={e:c for e,c in loop.items() if c}
        for m in range(1<<n):
            S=set(A)
            for k in range(n):
                if m>>k&1:S^=fm[k]
            tests+=1;fails+=not chain_lift(S,loop)
    print("(2) box",dim,"random sets A on the surface x all Q:",tests,"sets S, without lift:",fails)
    fails=tests=0
    for p in B.plaq:
        loop=bd(p,L0)
        for m in range(1<<n):
            S={p}
            for k in range(n):
                if m>>k&1:S^=fm[k]
            tests+=1;fails+=not chain_lift(S,loop)
    print("(3) box",dim,"single plaquette (all",len(B.plaq),"positions) x all Q:",tests,"sets S, without lift:",fails)
# (4) sites (x,y) in {0,1}^2, links (x,y,mu); a link variable taken across the seam is conjugated
def U(cfg,x,y,mu,N):
    conj=(x//2+y//2)%2;v=cfg[:,(x%2)*4+(y%2)*2+mu];return (-v)%N if conj else v
def Z(N,beta,cstar):
    cfg=np.array(list(itertools.product(range(N),repeat=8)));tot=np.ones(len(cfg))
    for x in range(2):
        for y in range(2):
            if cstar:F=(U(cfg,x,y,0,N)+U(cfg,x+1,y,1,N)-U(cfg,x,y+1,0,N)-U(cfg,x,y,1,N))%N
            else:F=(cfg[:,x*4+y*2]+cfg[:,((x+1)%2)*4+y*2+1]-cfg[:,x*4+((y+1)%2)*2]-cfg[:,x*4+y*2+1])%N
            tot*=np.exp(beta*np.cos(2*np.pi*F/N))
    return tot.mean()
for beta in(.5,1.,2.):
    t=np.tanh(beta/2);c=np.cosh(beta/2)**8
    print("(4) beta %.1f  periodic: Z4 %.8f Z2^2 %.8f | C*: Z4 %.8f Z2^2 %.8f | 1+t^8 %.8f (1+t^4)^2 %.8f"%(beta,Z(4,beta,0)/c,Z(2,beta/2,0)**2/c,Z(4,beta,1)/c,Z(2,beta/2,1)**2/c,1+t**8,(1+t**4)**2))
