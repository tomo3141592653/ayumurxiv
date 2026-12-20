"""E(W_n)/n の極限。粗い網の解を細かい網へ補間して出発点にし、双対(各辺の単位ベクトルの釣り合いの残り)で下からも挟む。
使い方: limit2.py 最大のn"""
import sys, math, time, numpy as np
from scipy.optimize import minimize
from scipy.interpolate import LinearNDInterpolator, NearestNDInterpolator
from mesh_family import net, U
C3=U/math.sqrt(3)
def arrays(n):
    P,Ed,C=net(n,.5); return np.array(P),np.array([(a,b) for a,b,_ in Ed]).reshape(-1,2).astype(int),np.array([(a,b) for a,b,_ in C])
def solve(n,X0,I,J):
    def f(x,ep):
        X=x.reshape(-1,2); G=np.zeros_like(X)
        D=X[I[:,0]]-X[I[:,1]]; r=np.sqrt((D**2).sum(1)+ep**2); g=.5*D/r[:,None]
        s=.5*r.sum()
        for c in range(2): G[:,c]+=np.bincount(I[:,0],g[:,c],len(X))-np.bincount(I[:,1],g[:,c],len(X))
        D=X[J[:,0]]-C3[J[:,1]]; r=np.sqrt((D**2).sum(1)+ep**2); g=D/r[:,None]; s+=r.sum()
        for c in range(2): G[:,c]+=np.bincount(J[:,0],g[:,c],len(X))
        return s,G.ravel()
    x=X0.ravel()
    for ep in (1e-5/n,1e-8/n):
        z=minimize(f,x,args=(ep,),jac=True,method='L-BFGS-B',options=dict(maxiter=20000,maxfun=40000,ftol=1e-16,gtol=1e-11,maxcor=30)); x=z.x
    s,g=f(x,1e-13); X=x.reshape(-1,2)
    # 双対: 単位ベクトルの場の釣り合いの残り g。置き方は半径1/sqrt3 の三角形の中で十分なので、E >= s - sum|g|*直径1
    return s,np.hypot(*g.reshape(-1,2).T).sum(),X
if __name__=='__main__':
    M=int(sys.argv[1]); n=8; prev=None; out=[]
    while n<=M:
        t=time.time(); P,I,J=arrays(n); q=P[:,:2]/(n-1)
        if prev is None: X0=-(P-(n-1)/3)@U*.1/n
        else:
            q0,Xp=prev; X0=LinearNDInterpolator(q0,Xp)(q); b=np.isnan(X0[:,0]); X0[b]=NearestNDInterpolator(q0,Xp)(q[b])
        s,res,X=solve(n,X0,I,J); out.append((n,s/n)); prev=(q,X)
        print(n,'E/n %.10f'%(s/n),'下から %.10f'%((s-res)/n),'T/E %.8f'%(2*n/s),'%.0fs'%(time.time()-t),flush=True)
        n*=2
    e=[v for _,v in out]; d=np.diff(e)
    print('差の比',d[:-1]/d[1:])
