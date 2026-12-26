"""平らな弦の1ループ: D=(1/2)(logdet_A+logdet_B-logdet_AuB-logdet_AnB) (横方向1成分あたり)。格子の Dirichlet ラプラシアン"""
import numpy as np, scipy.sparse as sp
from scipy.sparse.linalg import splu
def ld(mask):
    idx=-np.ones(mask.shape,int); idx[mask]=np.arange(mask.sum()); n=mask.sum()
    r=[];c=[]
    for a,b in ((idx[1:],idx[:-1]),(idx[:,1:],idx[:,:-1])):
        k=(a>=0)&(b>=0); r+=[a[k],b[k]]; c+=[b[k],a[k]]
    r=np.concatenate(r);c=np.concatenate(c)
    M=sp.csc_matrix((-np.ones(len(r)),(r,c)),(n,n))+4*sp.eye(n,format='csc')
    return np.log(np.abs(splu(M.tocsc(),permc_spec='MMD_AT_PLUS_A').U.diagonal())).sum()
def D(A,B): return .5*(ld(A)+ld(B)-ld(A|B)-ld(A&B))
print('十字 (4交点, 予想の傾き 1/9=0.11111)'); p=None
for L in (8,16,32,64,128):
    A=np.zeros((3*L,3*L),bool);B=A.copy(); A[L:2*L,:]=1; B[:,L:2*L]=1
    d=D(A,B); print(L,round(d,6),'傾き',None if p is None else round((d-p)/np.log(2),5)); p=d
print('同じ帯でずらした長方形 T×R (交点なし, 有限のはず)')
for L in (8,16,32,64):
    A=np.ones((8*L,3*L),bool);B=A.copy(); A[:,2*L:]=0; B[:,:L]=0
    d=D(A,B); T,l=8,1; print(L,round(d,6),'Luscher', round(np.pi/24*T*(1/1+1/3-2/2),6))
rng=np.random.default_rng(0); m=9
for t in range(300):
    A=rng.random((7,7))<.6;B=rng.random((7,7))<.6
    m=min(m,D(A,B)) if (A&B).any() else m
print('無作為の領域300組の最小の D',m)
