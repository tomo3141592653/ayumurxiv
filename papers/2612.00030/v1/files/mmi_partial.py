"""MMI for membranes with Gaussian mixtures on single edges (complete graphs, two-valued stiffness).
(1) Proposition 8: all edges at C Gaussian. (2) Open question 2: minimisation with gradients over all stiffnesses and probabilities."""
import numpy as np, itertools, sys, time
from scipy.optimize import minimize
from scipy.special import logsumexp
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 0)
def setup(N,parts):
    E=[(i,j) for i in range(N) for j in range(i+1,N)]+[(i,N) for i in range(N)]
    G=np.array(list(itertools.product((0,1),repeat=len(E))))
    regs={}
    for k in range(1,4):
        for I in itertools.combinations(range(3),k): regs[I]=sum((parts[i] for i in I),[])
    return E,G,regs
def obj(th,N,E,G,regs,n):
    m=len(E); a=np.clip(th[:2*m].reshape(m,2),-9,9); k=np.exp(a); lp=th[2*m:]; L0=-np.logaddexp(0,lp); L1=-np.logaddexp(0,-lp)
    K=np.where(G==0,k[:,0],k[:,1]); lw=np.where(G==0,L0,L1).sum(1)
    M=np.zeros((len(G),N,N))
    for e,(i,j) in enumerate(E):
        M[:,i,i]+=K[:,e]
        if j<N: M[:,j,j]+=K[:,e];M[:,i,j]-=K[:,e];M[:,j,i]-=K[:,e]
    f=0.;ga=np.zeros((m,2));gp=np.zeros(m);p1=np.exp(L1)
    for I,X in regs.items():
        sg=1 if len(I)!=2 else -1
        A=M[:,X][:,:,X];ld=np.linalg.slogdet(A)[1];Gi=np.linalg.inv(A);t=lw-n/2*ld;Z=logsumexp(t);w=np.exp(t-Z);f+=sg*Z
        pos={x:c for c,x in enumerate(X)}
        for e,(i,j) in enumerate(E):
            R=0
            if i in pos: R=R+Gi[:,pos[i],pos[i]]
            if j in pos: R=R+Gi[:,pos[j],pos[j]]
            if i in pos and j in pos: R=R-2*Gi[:,pos[i],pos[j]]
            d=-n/2*w*R*K[:,e]
            if np.ndim(d): ga[e,0]+=sg*d[G[:,e]==0].sum();ga[e,1]+=sg*d[G[:,e]==1].sum()
            gp[e]+=sg*((w*(G[:,e]-p1[e])).sum())
    return f,np.concatenate((ga.ravel(),gp))
def check_grad():
    s=setup(3,[[0],[1],[2]]);th=rng.normal(size=18);f,g=obj(th,3,*s,1);h=1e-6
    return max(abs((obj(th+h*np.eye(18)[i],3,*s,1)[0]-obj(th-h*np.eye(18)[i],3,*s,1)[0])/2/h-g[i]) for i in range(18))
if __name__=='__main__':
    print('gradient error %.1e'%check_grad())
    for N,parts in ((3,[[0],[1],[2]]),(4,[[0,1],[2],[3]]),(4,[[0],[1],[2,3]])):
        s=setup(N,parts);m=len(s[0]);C=parts[2];mn=9
        for _ in range(400):
            th=np.concatenate((3*rng.normal(size=2*m),2*rng.normal(size=m)))
            for e,(i,j) in enumerate(s[0]):
                if i in C or j in C: th[2*e+1]=th[2*e]
            f=obj(th,N,*s,int(rng.integers(1,8)))[0];mn=min(mn,f)
        print('(1) edges at C Gaussian:',N,parts,'min of MMI margin %.3e'%mn)
    t0=time.time()
    for N,parts in ((3,[[0],[1],[2]]),(4,[[0,1],[2],[3]]),(5,[[0,1],[2,3],[4]])):
        s=setup(N,parts);m=len(s[0])
        for n in (1,2,8,40):
            best=(9,)
            for _ in range(60 if N==3 else 25 if N==4 else 1):
                th=np.concatenate((2.5*rng.normal(size=2*m),2*rng.normal(size=m)))
                r=minimize(obj,th,args=(N,*s,n),jac=True,method='L-BFGS-B',bounds=[(-9,9)]*(3*m),options=dict(maxiter=300 if N<5 else 15))
                if r.fun<best[0]: best=(r.fun,r.x)
            print('(2)',N,parts,'n',n,'min %.3e'%best[0],'%.0fs'%(time.time()-t0),flush=True)
