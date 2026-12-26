"""Section 5.5: uniform U(1) coupling, Wilson action, charge q=3. Exact sum of the restricted model
(heights x in {0,1} above the plane, y in {0,1} below, zero elsewhere) by a cell-by-cell transfer matrix.
(1) D for the ring geometry of Theorem 3.  (2) Ratio of a less restricted sum to the restricted one for a 2x2 region.
(3) The minimal energy of the height model is submodular in the region (random convex potentials)."""
import numpy as np, itertools, sys
from scipy.special import ive
def region(w,M,Lam,left,block):
    R=np.zeros((M,w+Lam+M),bool)
    R[:w]=R[M-w:]=True
    R[:, w+Lam+M-w:]=True
    if block: R[:,w+Lam:]=True
    if left: R[:,:w]=True
    return R
def logZ(R,beta,q):
    u=lambda m:ive(m,beta)/ive(0,beta)
    H,L=R.shape; t=u(1)
    c=np.array([[u(q),u(q-1)*t],[u(q-1)*t,u(q-2)*t*t]])   # c[x,y]
    v=np.zeros((2,)*(2*H)); v[(0,)*(2*H)]=1; lg=0.
    T=np.array([[1,t],[t,1]])
    for col in range(L):
        for r in range(H):
            for k in (r,H+r):                # axes of x and y in row r; walls to the previous column
                v0=np.take(v,0,axis=k);v1=np.take(v,1,axis=k)
                if R[r,col]: v=np.stack((v0+t*v1,t*v0+v1),axis=k)
                else: v=np.stack((v0+t*v1,np.zeros_like(v0)),axis=k)
                if r>0:                      # walls to the row above
                    a=[slice(None)]*(2*H);a[k-1]=0;a[k]=1;v[tuple(a)]*=t
                    a[k-1]=1;a[k]=0;v[tuple(a)]*=t
                else:
                    a=[slice(None)]*(2*H);a[k]=1;v[tuple(a)]*=t
                if r==H-1:
                    a=[slice(None)]*(2*H);a[k]=1;v[tuple(a)]*=t
            if R[r,col]:
                for x in (0,1):
                    for y in (0,1):
                        a=[slice(None)]*(2*H);a[r]=x;a[H+r]=y;v[tuple(a)]*=c[x,y]/c[1,0]
        s=v.max();v/=s;lg+=np.log(s)
    for k in range(2*H): v=np.take(v,0,axis=0)+t*np.take(v,1,axis=0)
    return lg+np.log(v)
def Z(cells,beta,vals_up,layers2):
    u=lambda m:ive(np.abs(m),beta)/ive(0,beta); n=len(cells); nb=[(i,j) for i in range(n) for j in range(i) if abs(cells[i][0]-cells[j][0])+abs(cells[i][1]-cells[j][1])==1]
    deg=[4-sum(i in e for e in nb) for i in range(n)]
    v=np.array(vals_up); S=np.array(list(itertools.product(v,repeat=n)))
    lat=np.ones(len(S))
    for i,j in nb: lat*=u(S[:,i]-S[:,j])
    for i in range(n): lat*=u(S[:,i])**deg[i]
    if layers2:  # second layer in {0,1}
        T=np.array(list(itertools.product((0,1),repeat=n)));l2=np.ones(len(T))
        for i,j in nb: l2*=u(T[:,i]-T[:,j])
        for i in range(n): l2*=u(T[:,i])**(deg[i]+1)
        half=lat*sum(l2[k]*np.prod(u(S-T[k]),axis=1) for k in range(len(T)))
    else: half=lat*np.prod(u(S),axis=1)
    tot=0.
    P=u(np.arange(-20,21))
    for a in range(len(S)): tot+=half[a]*(half*np.prod(P[S[a]+S-3+20],axis=1)).sum()
    return tot
def energies():
    rng=np.random.default_rng(3); worst=9; cnt=0
    for tr in range(300):
        m=3;q=int(rng.integers(1,5));S=np.arange(-1,q+2); X=np.array(list(itertools.product(S,repeat=m)))
        def V():
            d=np.sort(rng.integers(0,6,size=12)) if rng.random()<.5 else np.sort(rng.random(12)*5); return np.r_[0,np.cumsum(d)]
        def half():
            out=[V() for _ in range(m)];nb={(i,j):V() for i in range(m) for j in range(i)}
            return sum(out[i][abs(X[:,i])] for i in range(m))+sum(nb[i,j][abs(X[:,i]-X[:,j])] for i,j in nb)
        H=half();P=[V() for _ in range(m)]
        E={}
        for A in itertools.product((0,1),repeat=m):
            T=H[:,None]+H[None]
            for i in range(m): T=T+P[i][np.minimum(abs(X[:,i][:,None]+X[:,i][None]-q*A[i]),12)]
            E[A]=T.min()
        for A in E:
            for B in E:
                d=E[A]+E[B]-E[tuple(map(max,A,B))]-E[tuple(map(min,A,B))]; worst=min(worst,d);cnt+=1
    print('(3) min of E(A)+E(B)-E(AuB)-E(AnB) = %.1e (%d pairs)'%(worst,cnt))
if __name__=='__main__':
    for w,M,N,beta in ((3,9,6,.5),(3,9,10,.5),(3,9,20,.46),(3,9,40,.46),(3,9,6,.7))+(((3,11,10,.5),) if '--large' in sys.argv else ()):
        z={(a,b):logZ(region(w,M,N,a,b),beta,3) for a in(0,1) for b in(0,1)}
        print('(1) w=%d M=%d length=%d beta=%g D=%.4f'%(w,M,N,beta,z[1,1]+z[0,0]-z[1,0]-z[0,1]),flush=True)
    cells=[(0,0),(0,1),(1,0),(1,1)]
    for b in (.4,.2,.1): print('(2) beta=%g ratio %.7f'%(b,Z(cells,b,range(-1,4),True)/Z(cells,b,(0,1),False)))
    energies()
