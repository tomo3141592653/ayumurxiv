"""P=det(C diag(z)+D)=z_1 A+B。連結な L で W=Im(B conj A) >= Σ_{j>=2} β_j か（β_j>=1、実部は任意）。
乱数の (C,D) を Sp(2n,Z) のランダムな語で作り、W を実部と β について局所的に下げる。"""
import itertools, sys, numpy as np
from scipy.optimize import minimize
n=int(sys.argv[1]); rng=np.random.default_rng(int(sys.argv[2])); sec=float(sys.argv[3])
import time; t0=time.time()
parts=[A for r in range(1,n//2+1) for A in itertools.combinations(range(n),r)]
def rand():
    M=np.hstack([np.zeros((n,n),int),np.eye(n,dtype=int)])
    for _ in range(rng.integers(n,4*n)):
        k=rng.integers(3)
        if k==0:
            j=rng.integers(n); c=M[:,j].copy(); M[:,j]=-M[:,n+j]; M[:,n+j]=c
        elif k==1:
            j=rng.integers(n); M[:,n+j]+=rng.choice([1,-1])*M[:,j]
        else:
            i,j=rng.choice(n,2,replace=False); s=rng.choice([1,-1]); M[:,n+j]+=s*M[:,i]; M[:,n+i]+=s*M[:,j]
    return M
def conn(M):
    return all(np.linalg.matrix_rank(M[:,list(A)+[n+a for a in A]].astype(float))>len(A) for A in parts)
def W(M,x,b):
    z=x+1j*b; C=M[:,:n]; D=M[:,n:]
    z0=z.copy(); z0[0]=0; B=np.linalg.det(C*z0+D); z0[0]=1; A=np.linalg.det(C*z0+D)-B
    return (B*np.conj(A)).imag
best=9;arg=None;cnt=0;seen=0
while time.time()-t0<sec:
    M=rand()
    if np.abs(M).max()>30 or not conn(M): continue
    cnt+=1
    f=lambda p:W(M,np.r_[0,p[:n-1]],np.r_[1,1+p[n-1:]**2])/(1+p[n-1:]**2).sum()
    for _ in range(3):
        r=minimize(f,np.r_[rng.normal(0,1.5,n-1),rng.normal(0,.5,n-1)],method="BFGS",options={"maxiter":60})
        if r.fun<best: best=r.fun;arg=(M.tolist(),r.x.round(3).tolist())
print(n,"連結",cnt,"min W/Σ",best); print(arg if best<1-1e-6 else "")
