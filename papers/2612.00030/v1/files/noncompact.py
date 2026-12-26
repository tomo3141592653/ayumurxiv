"""非コンパクト U(1): 双対は実数の抵抗網。鏡映対称な無作為の結合で K_ij<=0 (i≠j) を確かめる。＋t^4 の膜の一様な反例、＋Luscher の傾き"""
import numpy as np, sys, io, contextlib
rng=np.random.default_rng(5); m=-9
for _ in range(2000):
    n=8; P=4; g=np.triu(rng.random((n,n))*(rng.random((n,n))<.5),1); g=g+g.T; H=np.diag(g.sum(0)+rng.random(n))-g
    c=rng.random(P)*10**rng.uniform(-2,2,P)
    L=np.zeros((2*n,2*n)); L[:n,:n]=H; L[n:,n:]=H; Bm=np.zeros((P,2*n))
    for i in range(P): Bm[i,i]=1; Bm[i,n+i]=-1
    C=np.diag(c); M=L+Bm.T@C@Bm; K=C-C@Bm@np.linalg.solve(M,Bm.T@C)   # -logW = q K q/2
    m=max(m,(K-np.diag(np.diag(K))).max())
print('非対角の最大 (負か0なら不等式が成立):',m)
D=__file__.rsplit('/',1)[0]
exec(open(D+'/interacting.py').read().split("for name,f in")[0])
for name in ('t^4','NG  b*sqrt(1+t^2)'):
    f=fam[name]
    for b in (1.,): 
        for u in (1.,.1,.01): print(name,'輪の結合 1, 外への結合',u,'最小の D',mind(Zs([f(1.)]*4,[f(u)]*4,x,w)))
src=open(D+'/oneloop.py').read().split("print('十字")[0]; exec(src)
for l in (6,12,20):
    d=[]
    for T in (6,9):
        A=np.ones((T*l,3*l),bool);B=A.copy(); A[:,2*l:]=0; B[:,:l]=0; d.append(D(A,B))
    print('帯の幅',l,'単位長さあたりの D',(d[1]-d[0])/3,' Luscher π/72 =',np.pi/72)
