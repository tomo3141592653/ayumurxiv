"""査読: 定理2 (n=2, 無作為の多行 B_c, 2値混合)、命題3の星グラフ、命題5の係数、電荷 0,±1 だけの U(1)。"""
import numpy as np, itertools
rng=np.random.default_rng(1)
mn=9
for t in range(300):
    N=5; cells=5; n=2
    B=[rng.normal(size=(rng.integers(1,4),N))*(rng.random(N)<.7) for _ in range(cells)]+[np.eye(N)*.3]
    P=[b.T@b for b in B]; k=np.exp(rng.normal(size=(cells+1,2))*2); p=rng.random((cells+1,2))
    A=[0,1,2];Bb=[2,3,4]; Z=np.zeros(4)
    for c in itertools.product((0,1),repeat=cells+1):
        M=sum(k[i,c[i]]*P[i] for i in range(cells+1)); w=np.prod([p[i,c[i]] for i in range(cells+1)])
        for j,X in enumerate(([0,1,2,3,4],[2],A,Bb)): Z[j]+=w*np.linalg.det(M[np.ix_(X,X)])**(-n/2)
    mn=min(mn,np.log(Z[0]*Z[1]/Z[2]/Z[3]))
print('定理2 最小の D',mn)
print('星グラフ',all(min(x,2*k-2-x)==x-2*(x==k) for k in range(2,12) for x in range(k+1)))
# 命題5: K_ij = c_i d_ij - 2 c_i c_j G_ij, G=(L_up+2diag c)^-1
m=6;W=np.triu(rng.random((m,m)),1);W=W+W.T;g=rng.random(m);c=rng.random(m)
L=np.diag(W.sum(1)+g)-W; full=np.block([[L+np.diag(c),-np.diag(c)],[-np.diag(c),L+np.diag(c)]])
d=np.vstack([np.diag(c),-np.diag(c)]); K=np.diag(c)-d.T@np.linalg.solve(full,d)
print('命題5 係数の差',abs(K-(np.diag(c)-2*np.outer(c,c)*np.linalg.inv(L+2*np.diag(c)))).max())
# 電荷 0,±1 だけ (w=1+2t cos, t<=1/2)。3マス、上 L 層、面を貫く辺は t_d、鏡映対称
def restricted(Ly,trials,tmax=.5):
    H=range(-Ly,Ly+1); st=np.array(list(itertools.product(H,repeat=3))); n=len(st); best=(9,)
    f=lambda x,t:np.where(x==0,1.,np.where(abs(x)==1,t,0.))
    for _ in range(trials):
        r=lambda k:tmax*np.minimum(1,rng.random(k)**rng.choice([.05,.3,1,5],size=k)*1.02)
        layers=[]
        for l in range(Ly):
            e=r(2);o=r((3))
            v=f(st[:,0]-st[:,1],e[0])*f(st[:,1]-st[:,2],e[1])
            for i in range(3): v=v*f(st[:,i],o[i])**1
            layers.append(v)
        V=np.prod(f(st,0+r(3)),axis=1)*layers[-1]
        for l in range(Ly-2,-1,-1):
            tt=r(3); T=np.prod(f(st[:,None]-st[None],tt),axis=2); V=layers[l]*(T@V)
        td=r(3)*rng.choice([1e-3,.1,1]); Z=[]
        for A in ((1,1,1),(0,1,0),(1,1,0),(0,1,1)):
            T=np.prod(f(st[:,None]-st[None]-np.array(A),td),axis=2); Z.append(V@T@V)
        D=np.log(Z[0]*Z[1]/Z[2]/Z[3])
        if D<best[0]: best=(D,_)
    return best
for tm in (.5,1.): print('電荷0,±1 だけの U(1) tmax',tm,'1層',restricted(1,4000,tm),'2層',restricted(2,600,tm))
