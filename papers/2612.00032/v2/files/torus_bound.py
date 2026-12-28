"""Theorem 2(c): 0 < 1 - Z4/Z2^2 <= 1 - sum_c pi_c^2, pi_c = probability of the homology class c of a closed set in
the Z2 theory with weight t^area. The Z4 polynomial is read from output/torus_exact_<L>.txt.  usage: torus_bound.py L1 L2 L3"""
import sys,itertools,ast,numpy as np
from fractions import Fraction as F
from lat import *
L=tuple(map(int,sys.argv[1:4]));tag="".join(map(str,L))
A=ast.literal_eval(next(l for l in open("output/torus_exact_%s.txt"%tag) if l.startswith("Z4 ")).split(None,1)[1])
P=[(x,i,j) for x in itertools.product(*map(range,L)) for i,j in((0,1),(0,2),(1,2))];idx={p:k for k,p in enumerate(P)};n=len(P)
g=[]
for x in list(itertools.product(*map(range,L)))[:-1]:
    r=np.zeros(n,int)
    for p in cube_faces(x,L):r[idx[p]]^=1
    g.append(r)
for i,j in((0,1),(0,2),(1,2)):
    k=3-i-j;g.append(np.array([int(p[1:]==(i,j) and p[0][k]==0) for p in P]))
g=np.array(g);K=len(g);c=np.array(list(itertools.product(range(2),repeat=K)));ar=((c@g)%2).sum(1);cl=c[:,-3]*4+c[:,-2]*2+c[:,-1]
pol=np.zeros((8,n+1),dtype=object);np.add.at(pol,(cl,ar),1)       # the last three generators are the three planes: they give the class
ok=True
for t in(F(1,10),F(3,10),F(1,2),F(7,10),F(9,10)):
    z=[sum(int(a)*t**i for i,a in enumerate(pol[k])) for k in range(8)];Z2=sum(z);Z4=sum(a*t**i for i,a in enumerate(A))
    lhs=1-Z4/Z2**2;rhs=1-sum(x*x for x in z)/Z2**2;ok&=0<lhs<=rhs
    print("lattice",L,"t=%s  1-Z4/Z2^2 = %.6e  <=  1-sum pi_c^2 = %.6e   pi_0 = %.8f"%(t,float(lhs),float(rhs),float(z[0]/Z2)))
print("bound holds:",ok)
