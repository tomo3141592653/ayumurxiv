"""Theorem 3, combinatorial part. In a box, every set S with boundary = loop modulo 2 is A + boundary(Q) for a set Q of cubes.
For each region A: the number of S without a lift, and the number of those that avoid the plaquettes cut in beta'
(Theorem 3 says: none, if A has no holes).   usage: sandwich_sets.py nx ny hu hd [all|some]"""
import sys,itertools
from box import *
nx,ny,hu,hd=map(int,sys.argv[1:5]);B=Box(nx,ny,hu,hd);n=len(B.cubes)
pid={p:k for k,p in enumerate(B.plaq)};fm=[sum(1<<pid[p] for p in cube_faces(c,L0)) for c in B.cubes]
def regions():
    if len(sys.argv)>5 and sys.argv[5]=="hole":return
    if len(sys.argv)>5 and sys.argv[5]=="all":
        for m in range(1,1<<len(B.cells)):yield [c for k,c in enumerate(B.cells) if m>>k&1]
    else:
        yield [(0,0)];yield [(0,0),(0,1)];yield [(0,0),(1,1)]
        if nx>=2 and ny>=2:yield [(0,0),(0,1),(1,0)]
        if nx>=3 and ny>=3:
            yield [(1,1)];yield [(1,1),(1,2)];yield [c for c in B.cells if c!=(1,1)];yield [(0,0),(0,1),(0,2),(1,0),(1,2)];yield B.cells
tot=0
for A in regions():
    loop=B.loop(A);am=sum(1<<pid[((x,y,0),0,1)] for x,y in A);cm=sum(1<<pid[p] for p in B.cut(A));nl=nlc=kept=0;t=am;hist={}
    O=[B.cid[c] for c in B.outer(A)];qO=0
    for m in range(1<<n):
        if m:
            g=m^(m>>1);pg=(m-1)^((m-1)>>1);t^=fm[(g^pg).bit_length()-1]
        g=m^(m>>1)
        if t&cm==0:
            kept+=1
            if any(g>>o&1 for o in O):qO+=1
        if not lift([B.plaq[k] for k in range(len(B.plaq)) if t>>k&1],L0,loop):
            nl+=1;nlc+=(t&cm==0);a=bin(t).count('1')-len(A);hist[a]=hist.get(a,0)+1
    print("box",B.dim,"A",A,"no holes",B.no_holes(A),"| sets S:",1<<n,"without lift:",nl,"| S avoiding the cut:",kept,"with a cube of O in Q:",qO,"without lift:",nlc,"| area minus |A| of the sets without lift:",dict(sorted(hist.items())),flush=True)
    tot+=nlc if B.no_holes(A) else 0
print("regions without holes: sets that avoid the cut and have no lift, in total:",tot)
# a region with a hole, two layers above the plane: the cut is empty and a set without a lift survives
if (nx,ny)==(3,3):
    B2=Box(3,3,2,1);A=[c for c in B2.cells if c!=(1,1)];S=add_boundary({((x,y,0),0,1) for x,y in A},{(1,0,0),(1,1,0),(1,1,-1),(1,2,-1)},L0)
    print("hole: box",B2.dim,"A = ring of 8 cells, no holes",B2.no_holes(A),"cut",len(B2.cut(A)),"; S = A + boundary of a tube of four cubes through the hole: area",len(S),"lift",lift(S,L0,B2.loop(A)))
