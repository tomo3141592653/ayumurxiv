"""補題（既約な階数4の原始ラグランジアン L, y>=1 で H_y^2 >= 2 sqrt(15) y^2, H_1>=4）の反例探し。
Sp(8,Z) の初等生成元を (0|I) にランダムに掛けて L を作る（原始性とラグランジアン性は保たれる）。
既約 <=> どの真部分集合 A でも C_A D_A^t が非対称（P_A L が L に入る <=> omega(P_A v,w)=0）。"""
import numpy as np, itertools, random, math, time
from collections import Counter
random.seed(1); n=4; t0=time.time()
subs=[list(A) for k in (1,2) for A in itertools.combinations(range(n),k)]
I4=list(itertools.combinations(range(8),4)); kk=np.array([sum(i<4 for i in I) for I in I4])
seen=Counter(); worst=(9e9,); mn=Counter(); bad=0; tot=0
while time.time()-t0<40:
    C=np.zeros((4,4),int); D=np.eye(4,dtype=int)
    for _ in range(random.randint(3,14)):
        i,j=random.sample(range(4),2); s=random.choice((1,-1)); g=random.randrange(5)
        if g==0: C[:,i],D[:,i]=D[:,i].copy(),-C[:,i].copy()           # J_i
        elif g==1: D[:,i]+=s*C[:,i]                                     # 対角の並進
        elif g==2: D[:,i]+=s*C[:,j]; D[:,j]+=s*C[:,i]                    # 非対角の並進
        elif g==3: C[:,i]+=s*C[:,j]; D[:,j]-=s*D[:,i]                    # GL
        else: C[:,i]+=s*D[:,i]
    assert (C@D.T==D@C.T).all()
    if any((C[:,A]@D[:,A].T==(C[:,A]@D[:,A].T).T).all() for A in subs): continue
    M=np.hstack([C,D]); m=np.rint(np.linalg.det(np.array([M[:,I] for I in I4],float))).astype(int)
    assert math.gcd(*map(int,m))==1
    al=np.bincount(kk,weights=m.astype(float)**2,minlength=5); h=al.sum(); tot+=1
    r=np.linalg.matrix_rank(C); seen[int(r)]+=1
    if h<=30:mn[int(h)]+=1
    for y in (1,1.2,1.5,1.9,2,2.5,3,5,10):
        q=sum(al[k]*y**(2*k) for k in range(5))/y**2
        if q<2*math.sqrt(15)-1e-9: bad+=1
        if q<worst[0]: worst=(q,y,al.tolist(),int(r))
print("irreducible",tot,"rank C",dict(seen),"violations",bad); print("min H_y^2/y^2",worst,"bound",2*math.sqrt(15)); print("H_1^2<=30:",sorted(mn.items()))
