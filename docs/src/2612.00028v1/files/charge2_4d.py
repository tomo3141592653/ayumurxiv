# 24枚の S0 と S の外の面 p: 結合を S∪{p} だけに置いて (4) を全部足し、W2[Z4] と (W1[Z2])^2 の分子の差を整数で数える
import itertools,numpy as np
from collections import Counter
d=(2,2,1,1);S0=[0,1,3,9,13,16,22,26,31,32,41,42,43,45,48,49,52,53,56,59,61,62,66,71]
L={};F=[]
for x in itertools.product(*(range(k+1) for k in d)):
    for i in range(4):
        if x[i]<d[i]:L[x,i]=len(L)
up=lambda x,i:tuple(v+(k==i) for k,v in enumerate(x))
for x in itertools.product(*(range(k+1) for k in d)):
    for i in range(4):
        for j in range(i+1,4):
            if x[i]<d[i] and x[j]<d[j]:
                r=np.zeros(len(L),int);r[L[x,i]]+=1;r[L[up(x,i),j]]+=1;r[L[up(x,j),i]]-=1;r[L[x,j]]-=1;F.append(r)
F=np.array(F);deg=np.abs(F[S0]).sum(0);print("面",len(F),"S の辺",(deg>0).sum(),"次数",Counter(deg[deg>0]))
def sols(P,N,ell):   # 深さ優先で dm=ell (mod N) の鎖を全部
    rows=F[P];last={};[last.__setitem__(l,k) for k in range(len(P)) for l in np.nonzero(rows[k])[0]]
    if any((ell[l]%N) and l not in last for l in range(len(ell))):return []
    out=[];m=[0]*len(P);cl=[[l for l in last if last[l]==k] for k in range(len(P))]
    def rec(k,cur):
        if k==len(P):out.append(tuple(m));return
        for a in range(N):
            c=cur+a*rows[k]
            if all((c[l]-ell[l])%N==0 for l in cl[k]):m[k]=a;rec(k+1,c)
        m[k]=0
    rec(0,np.zeros(len(ell),int));return out
lee=[0,1,2,1]
def poly(P,N,ell):return Counter(sum((lee[a] if N==4 else a) for a in m) for m in sols(P,N,ell))
def sq(c):
    o=Counter()
    for a,x in c.items():
        for b,y in c.items():o[a+b]+=x*y
    return o
z=0*F[0];seen=Counter()
for p in range(len(F)):
    P=S0+([p] if p not in S0 else [])
    # 面を辺の共有が続く順に
    Q=[P[0]];R=P[1:]
    while R:
        k=max(R,key=lambda f:(np.abs(F[Q]).sum(0)[F[f]!=0]>0).sum());Q.append(k);R.remove(k)
    t=[poly(Q,4,z),sq(poly(Q,2,z)),poly(Q,4,2*F[p]),sq(poly(Q,2,F[p]))]
    seen["p∈S" if p in S0 else "p∉S",str([sorted(c.items()) for c in t])]+=1
for k,v in seen.items():print(k[0],v,"枚: Z[Z4],Z[Z2]^2,num2[Z4],num1[Z2]^2 =",k[1])
