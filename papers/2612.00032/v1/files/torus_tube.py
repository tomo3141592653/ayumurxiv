"""Theorem 1: on the periodic lattice L1 x L2 x L3 (L1,L2>=2, L3>=3) the set S = plane + boundary of the tube has no lift.
(1) the rule for the forced sign across a link that lies in exactly two plaquettes of S, in terms of normals (Lemma 2);
(2) the closed path of the proof: every plaquette is in S, every link crossed lies in exactly two plaquettes of S, and the
    forced signs multiply to -1;  (3) independent test by linear algebra over GF(2);  (4) the area of S;
(5) the lattice 2x2x2 and lattices in four dimensions."""
import itertools
from collections import defaultdict
from lat import *
# (1) Lemma 2. Sign e_p <-> normal e_p * s_k * (unit vector k), k the direction orthogonal to p, s=(+,-,+)
# (the right-hand rule: the plaquette (x,0,2) is oriented x then z, and x cross z = -y).
# At a link in exactly two plaquettes p,p' the lift needs e_p c + e_p' c' = 0 with c,c' the coefficients of the link.
def centre(p):
    x,i,j=p;c=[2*t for t in x];c[i]+=1;c[j]+=1;return c      # doubled coordinates
def normal_dir(p):return 3-p[1]-p[2]
L0=(0,0,0);ok=True;n=0
P=[((x,y,z),i,j) for x,y,z in itertools.product(range(3),repeat=3) for i,j in((0,1),(0,2),(1,2))]
for p,q in itertools.combinations(P,2):
    bp,bq=bd(p,L0),bd(q,L0)
    for e in set(bp)&set(bq):
        n+=1;rel=-bp[e]*bq[e]           # e_q = rel * e_p
        kp,kq=normal_dir(p),normal_dir(q);cp,cq=centre(p),centre(q)
        sg=(1,-1,1)
        if kp==kq:ok&=rel==1            # coplanar neighbours: equal normals
        else:
            sp=1 if cq[kp]>cp[kp] else -1   # side of the plane of p on which q lies
            sq=1 if cp[kq]>cq[kq] else -1   # side of the plane of q on which p lies
            # normal of p towards q (e_p=sp)  <=>  normal of q towards p (e_q=sq)
            ok&=rel==sp*sg[kp]*sq*sg[kq]
print("(1) Lemma 2 checked on",n,"pairs of plaquettes that share a link:",ok)
# (2),(3),(4)
def path(L):
    P0=((0,-1,0),0,1);P1=((1,-1,0),0,1);F0=((0,0,0),0,2);F1=((0,0,1),0,2);G=[((1,0,z),0,2) for z in range(1,L[2])]
    pl=[P0,F0,F1]+G+[P1,P0]
    ed=[((0,0,0),0),((0,0,1),0),((1,0,1),2)]+[((1,0,z+1),0) for z in range(1,L[2]-1)]+[((1,0,0),0),((1,-1,0),1)]
    return [(canon(p[0],L),p[1],p[2]) for p in pl],[(canon(e[0],L),e[1]) for e in ed]
bad=[];areas={}
for L in itertools.product(range(2,7),range(2,7),range(3,8)):
    S=add_boundary(plane(L),tube(L),L);deg=defaultdict(list)
    for p in S:
        for e in bd(p,L):deg[e].append(p)
    pl,ed=path(L);sign=1;good=len(pl)==len(ed)+1 and len(set(pl[:-1]))==len(pl)-1
    for a,b,e in zip(pl,pl[1:],ed):
        good&=a in S and b in S and sorted(deg[e])==sorted([a,b])
        if good:sign*=-bd(a,L)[e]*bd(b,L)[e]
    good&=sign==-1
    good&=not lift(S,L)                                           # (3)
    good&=len(S)==L[0]*L[1]+4*L[2]+(0 if L[0]==2 else 2)          # (4)
    areas[L]=len(S)
    if not good:bad.append(L)
print("(2)-(4) lattices L1,L2 in 2..6, L3 in 3..7:",5*5*5,"checked, failures:",bad)
print("    areas, e.g.",{L:areas[L] for L in((2,2,3),(3,3,3),(4,4,4),(6,6,7))})
print("    larger lattices:",{L:lift(add_boundary(plane(L),tube(L),L),L) for L in((2,2,9),(7,3,12),(10,10,10))})
# the plane alone, and the plane with a tube that returns on the same side, do have lifts
L=(4,4,4);print("    controls (must be True): plane",lift(plane(L),L),"; plane + two cubes on the same side",lift(add_boundary(plane(L),{(0,0,0),(1,0,0)},L),L),"; tube alone",lift(add_boundary(set(),tube(L),L),L))
# (5) 2x2x2: plane + boundary of the two cubes (0,0,0),(1,0,1)
L=(2,2,2);S=add_boundary(plane(L),{(0,0,0),(1,0,1)},L);print("(5) 2x2x2: area",len(S),"lift",lift(S,L))
# four dimensions: the same set in a three-dimensional slice of a periodic lattice
def lift4(L3,L4):
    S=[(p[0]+(0,),p[1],p[2]) for p in add_boundary(plane(L3),tube(L3),L3)];return lift(S,L3+(L4,))
print("    four-dimensional periodic lattices (slice x4=0):",{(L3,L4):lift4(L3,L4) for L3,L4 in(((2,2,3),2),((3,3,3),3),((2,3,4),5))})
