"""4次元 Z2 の違反を、(1) longdouble で検算し (2) A,B,A∪B,A∩B がどれも単純ループ（連結・穴なし・角だけの接触なし、空も可）の組に限って調べ、違反が大きくなる結合を探す。"""
import numpy as np, time, sys
from z2_4d_aniso import lat,allW
Lx,Ly=2,3; G=lat(Lx,Ly); m=6
def simple(A):
    c={divmod(i,Ly) for i in range(m) if A>>i&1}
    if not c: return True
    st=[next(iter(c))];seen=set(st)
    while st:
        x,y=st.pop()
        for q in ((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
            if q in c and q not in seen: seen.add(q);st.append(q)
    if seen!=c:return False
    return not any(((x,y) in c)==((x+1,y+1) in c)!=((x+1,y) in c)==((x,y+1) in c) and ((x,y) in c)!=((x+1,y) in c) for x in range(-1,Lx) for y in range(-1,Ly))
P=[(a,b) for a in range(64) for b in range(a) if a&b not in (a,b)]
Q=[(a,b) for a,b in P if all(map(simple,(a,b,a|b,a&b)))]
def w(K,PP,dt=float):
    _,W=allW(G,*np.asarray(K,dt),1);l=np.log(W);p=np.array(PP);d=l[p[:,0]|p[:,1]]+l[p[:,0]&p[:,1]]-l[p[:,0]]-l[p[:,1]];k=d.argmin();return float(d[k]),PP[k]
seed=int(sys.argv[1]);PP=Q if sys.argv[2]=="simple" else P;rng=np.random.default_rng(seed)
t=time.time();best=(9,);n=0
while time.time()-t<38:
    K=np.exp(rng.uniform(np.log(.03),np.log(2.5),4)) if best[0]>-1e-9 or rng.random()<.2 else best[2]*np.exp(rng.normal(0,.2,4))
    r=w(K,PP);n+=1
    if r[0]<best[0]:best=(*r,K)
f=lambda a:[divmod(i,Ly) for i in range(m) if a>>i&1]
print(sys.argv[2],"組",len(PP),"試行",n,"最小 %.3e"%best[0],"A",f(best[1][0]),"B",f(best[1][1]),"K(xy,xz,xt,zt)",best[2].round(3),"longdouble %.3e"%w(best[2],[best[1]],np.longdouble)[0])
