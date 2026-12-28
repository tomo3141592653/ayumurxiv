"""Remark after Theorem 1: the action with two couplings, weights u(0),u(1),u(2),u(3) = 1,a,b,a for Z4 and
1,a,a,b for the characters 1,U,V,UV of Z2xZ2. Periodic 2x2x2 lattice, exact two-variable generating functions."""
import itertools,numpy as np
from fractions import Fraction as F
from lat import *
L=(2,2,2);P=[(x,i,j) for x in itertools.product(*map(range,L)) for i,j in((0,1),(0,2),(1,2))];idx={p:k for k,p in enumerate(P)};n=len(P)
g=[]
for x in list(itertools.product(*map(range,L)))[:-1]:
    r=np.zeros(n,int)
    for i,j in((0,1),(0,2),(1,2)):
        k=3-i-j;r[idx[(shift(x,k,L),i,j)]]+=1;r[idx[(x,i,j)]]-=1
    g.append(r)
for i,j in((0,1),(0,2),(1,2)):
    k=3-i-j;g.append(np.array([int(p[1:]==(i,j) and p[0][k]==0) for p in P]))
g=np.array(g)
c4=np.array(list(itertools.product(range(4),repeat=10)));m=(c4@g)%4
A=np.zeros((n+1,n+1),dtype=object);np.add.at(A,((m%2).sum(1),(m==2).sum(1)),1)          # (number of odd, number of 2)
c2=np.array(list(itertools.product(range(2),repeat=10)));s=(c2@g)%2;B=np.zeros((n+1,n+1),dtype=object)
for r in s:
    np.add.at(B,((s^r).sum(1),(s&r).sum(1)),1)                                           # (|m1+m2|, |m1 and m2|)
print("terms: Z4",A.sum(),"Z2xZ2",B.sum());D=B-A
print("nonzero differences (odd,twos):",{(i,j):int(D[i,j]) for i in range(n+1) for j in range(n+1) if D[i,j]})
ok=True
for a,b in((F(1,2),F(1,4)),(F(1,2),F(1,10)),(F(1,2),F(9,10)),(F(3,10),F(-1,2)),(F(9,10),F(1,5)),(F(1,10),F(0))):
    z4=sum(int(A[i,j])*a**i*b**j for i in range(n+1) for j in range(n+1));z2=sum(int(B[i,j])*a**i*b**j for i in range(n+1) for j in range(n+1))
    ok&=z4<z2;print("a=%s b=%s  Z4/Z(Z2xZ2) = %.10f"%(a,b,float(z4/z2)))
print("Z4 < Z(Z2xZ2) in all cases:",ok)
