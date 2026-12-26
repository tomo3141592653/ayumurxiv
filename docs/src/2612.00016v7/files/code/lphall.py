"""群に分けずに、Type I の高さの並び T ⊂ [0, L) ごとに、証明済みの局所不等式（Type II なしの世界）だけから
Hall: Σ_{h=−5}^{max T − 1} c ≥ 2|T| が出るかを線形計画で調べる（部分区間は部分の並びとして別に数えられる）。
python3 lphall.py L [--no-pairs] [--pair8] ..."""
import sys, itertools
import numpy as np
from scipy.optimize import linprog
L=int(sys.argv[1]); use=set(['I1','R4','D','pairs','T']); use_val={}
for a in sys.argv[2:]:
    if a.startswith('--no-'): use.discard(a[5:])
    elif a.startswith('--') and '=' in a: k,v=a[2:].split('='); use.add(k); use_val[k]=float(v)
    elif a.startswith('--'): use.add(a[2:])
bad=[]; cnt=0
for mask in range(1,1<<L):
    T=[k for k in range(L) if mask>>k&1]
    if T[0]!=0: continue            # 最低の送り手を 0 にそろえる
    cnt+=1
    H=list(range(-6,max(T)+1)); idx={h:i for i,h in enumerate(H)}
    A=[];b=[]
    def ge(hs,val):
        row=np.zeros(len(H))
        for h in hs: row[idx[h]]-=1
        A.append(row); b.append(-val)
    for x in T:
        if 'I1' in use: ge(range(x-5,x),4)
        if 'R4' in use: ge(range(x-4,x),2)
        if 'D' in use: ge([x-2],1)
    if 'pairs' in use:
        for x,y in itertools.combinations(T,2):
            d=y-x
            if d==1: ge(range(x-4,x+1),4)
            elif d==2: ge(range(x-4,x+2),4)
            elif d==3: ge(range(x-4,x+3),4)
            elif d==4: ge(range(x-5,x+4),4)
    if 'pair8' in use:
        for x,y in itertools.combinations(T,2):
            if 1<=y-x<=3: ge(range(x-5,y),8)
    for k in range(3,8):
        if ('run%d'%k) in use:
            for x in T:
                if all(x+i in T for i in range(k)): ge(range(x-5,x+k-1),int(use_val.get('run%d'%k,4*k)))
    if 'T' in use:
        for x in T:
            if x+1 in T and x+2 in T: ge([x,x+1,x+2],1)
    cobj=np.zeros(len(H))
    for h in range(-5,max(T)): cobj[idx[h]]=1
    res=linprog(cobj,A_ub=np.array(A),b_ub=np.array(b),bounds=[(0,None)]*len(H),method='highs')
    v=res.fun-2*len(T)
    if v<-1e-9: bad.append((round(v,2),T))
bad.sort()
print('L',L,'並び',cnt,'負',len(bad),'最悪',bad[:6])
