"""Periodic lattice L1 x L2 x L3: exact generating functions of the closed 2-chains.
Z4: sum over closed chains m with values in Z_4 of t^(Lee weight), weights (0,1,2,1)  = Z^{Z4} in the normalisation (4).
Z2: sum over closed sets of t^(area); the square is the Z2 x Z2 theory.   usage: torus_exact.py L1 L2 L3"""
import sys,itertools,numpy as np
from lat import *
L=tuple(map(int,sys.argv[1:4]))
P=[(x,i,j) for x in itertools.product(*map(range,L)) for i,j in((0,1),(0,2),(1,2))];idx={p:k for k,p in enumerate(P)};n=len(P)
cubes=list(itertools.product(*map(range,L)))
def cube_bd(x):      # integer boundary of a cube, all cubes oriented alike
    r=np.zeros(n,int)
    for i,j in((0,1),(0,2),(1,2)):
        k=3-i-j;s=(1,-1,1)[k];r[idx[(shift(x,k,L),i,j)]]+=s;r[idx[(x,i,j)]]-=s
    return r
g=[cube_bd(x) for x in cubes[:-1]]
for i,j in((0,1),(0,2),(1,2)):
    k=3-i-j;r=np.zeros(n,int)
    for p in P:
        if p[1:]==(i,j) and p[0][k]==0:r[idx[p]]=1
    g.append(r)
g=np.array(g);K=len(g)
# every generator is closed over the integers
E={}
for a,p in enumerate(P):
    for e,c in bd(p,L).items():E.setdefault(e,np.zeros(n,int))[a]=c
D=np.array(list(E.values()));assert not (D@g.T).any()
def enum(N,wt):
    wt=np.array(wt);lo=min(K,8);hi=K-lo;top=n*wt.max()
    cl=np.array(list(itertools.product(range(N),repeat=lo)),dtype=np.int64);Ml=(cl@g[:lo])%N
    out=np.zeros(top+1,dtype=object)
    for ch in itertools.product(range(N),repeat=hi):
        h=(np.array(ch,dtype=np.int64)@g[lo:])%N if hi else 0
        w=wt[(Ml+h)%N].sum(1);out+=np.bincount(w,minlength=top+1).astype(object)
    return out
A=enum(4,[0,1,2,1]);B=enum(2,[0,1]);B2=np.convolve(B,B);B2=np.concatenate([B2,np.zeros(len(A)-len(B2),dtype=object)]) if len(B2)<len(A) else B2
print("lattice",L,"number of Z4 chains",sum(A),"= 4^%d"%K,sum(A)==4**K,"; Z2 sets squared",sum(B2))
print("Z4    ",[int(a) for a in A]);print("Z2^2  ",[int(a) for a in B2]);dif=[int(b-a) for a,b in zip(A,B2)];print("Z2^2-Z4",dif)
f=next(i for i,x in enumerate(dif) if x);print("first difference at order t^%d, coefficient %d"%(f,dif[f]))
from fractions import Fraction as F
for t in(F(1,10),F(3,10),F(1,2),F(7,10),F(9,10)):
    z4=sum(int(a)*t**i for i,a in enumerate(A));z2=sum(int(a)*t**i for i,a in enumerate(B2));print("t=%s  Z4/Z2^2 = %.12f  Z4<Z2^2 %s"%(t,float(z4/z2),z4<z2))
