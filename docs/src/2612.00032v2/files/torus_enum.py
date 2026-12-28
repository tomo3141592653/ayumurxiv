"""All closed sets (2-cycles modulo 2) of a small periodic lattice: how many have no lift, by area, and their homology class.
usage: torus_enum.py L1 L2 L3 [L4]"""
import sys,itertools
from collections import defaultdict
from lat import *
L=tuple(map(int,sys.argv[1:]));d=len(L)
P=[(x,i,j) for x in itertools.product(*map(range,L)) for i,j in itertools.combinations(range(d),2)]
E={e:k for k,e in enumerate((x,i) for x in itertools.product(*map(range,L)) for i in range(d))}
B=[bd(p,L) for p in P]
row=[sum(1<<E[e] for e,c in b.items() if c%2) for b in B]     # boundary modulo 2 as a bitmask of links
# kernel of the boundary modulo 2
piv={};K=[]
for i,r in enumerate(row):
    t=1<<i
    while r:
        h=r.bit_length()
        if h in piv:r^=piv[h][0];t^=piv[h][1]
        else:piv[h]=(r,t);break
    if not r:K.append(t)
k=len(K)
# homology class modulo 2: for each pair of directions i<j, the parity of the number of plaquettes of S in the
# directions i,j that meet the dual torus x_i=x_j=0 (in three dimensions: a line orthogonal to these plaquettes)
def cls(t):
    out=[]
    for i,j in itertools.combinations(range(d),2):
        out.append(sum(1 for a,p in enumerate(P) if t>>a&1 and p[1]==i and p[2]==j and p[0][i]==0 and p[0][j]==0)%2)
    return tuple(out)
def nolift(t):
    S=[a for a in range(len(P)) if t>>a&1];T=defaultdict(int);pv={}
    for a in S:
        for e,c in B[a].items():T[e]+=c
    r=sum(1<<E[e] for e,c in T.items() if (c//2)%2)
    if not r:return False
    for a in S:
        x=row[a]
        while x:
            h=x.bit_length()
            if h in pv:x^=pv[h]
            else:pv[h]=x;break
    while r:
        h=r.bit_length()
        if h in pv:r^=pv[h]
        else:return True
    return False
cnt=defaultdict(int);tot=defaultdict(int);zero_class_bad=0;t=0;first=None
for m in range(1,1<<k):                       # Gray code
    g=m^(m>>1);pg=(m-1)^((m-1)>>1);t^=K[(g^pg).bit_length()-1]
    a=bin(t).count("1");tot[a]+=1
    if nolift(t):
        cnt[a]+=1;c=cls(t)
        if not any(c):zero_class_bad+=1
        if first is None or a<first[0]:first=(a,[P[b] for b in range(len(P)) if t>>b&1])
print("lattice",L,"plaquettes",len(P),"closed sets",1<<k)
print("  without a lift, by area:",dict(sorted(cnt.items())),"total",sum(cnt.values()))
print("  of these with trivial homology class:",zero_class_bad)
sides=sorted(L);print("  smallest area",min(cnt) if cnt else None,"; smallest cross-section",sides[0]*sides[1])
if first:print("  one smallest set:",first[1])
