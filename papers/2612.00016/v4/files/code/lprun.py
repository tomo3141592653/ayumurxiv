"""連続 L 個の Type I（と任意の指定集合）で、証明済み＋仮定の不等式から Hall が出るか。python3 lprun.py r3v q4"""
import sys, itertools
import numpy as np
from scipy.optimize import linprog
r3v=float(sys.argv[1]); 
def solve(T,r3v,q8=8,extra=()):
    H=list(range(min(T)-6,max(T)+1)); idx={h:i for i,h in enumerate(H)}
    A=[];b=[]
    def ge(hs,val):
        row=np.zeros(len(H))
        for h in hs: row[idx[h]]-=1
        A.append(row); b.append(-val)
    S=set(T)
    for x in T:
        ge(range(x-5,x),4); ge(range(x-4,x),2); ge([x-2],1)
        for g,(lo,hi) in {1:(-4,0),2:(-4,1),3:(-4,2),4:(-5,3)}.items():
            if x+g in S: ge(range(x+lo,x+hi+1),4)
        for g in (1,2,3):
            if x+g in S: ge(range(x-5,x+g),q8)
        if x+1 in S and x+2 in S: ge(range(x-5,x+2),r3v); ge([x,x+1,x+2],1)
    cobj=np.zeros(len(H))
    for h in range(min(T)-5,max(T)): cobj[idx[h]]=1
    res=linprog(cobj,A_ub=np.array(A),b_ub=np.array(b),bounds=[(0,None)]*len(H),method='highs')
    return res.fun-2*len(T)
for L in (3,5,8,12,16,20,24,30,40):
    print(L, round(solve(list(range(L)),r3v),3))
