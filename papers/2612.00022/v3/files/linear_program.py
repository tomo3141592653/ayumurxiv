# LP: unknown a on grid theta; constraints F convex (discrete in u), tan(th/2)a' nondecreasing; sigma or a(pi/2) normalised
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import lil_matrix,vstack
def run(mode,n=500):
    t=np.linspace(0,1,n+1); th=4*np.arctan(t);u=t**2
    # var F_i at i=0..n, F_n=0 ; F0=kappa/4. a_i=F_i/t_i i>=1
    A=lil_matrix((2*n,n+1));b=np.zeros(2*n);r=0
    for i in range(1,n):
        d1=u[i]-u[i-1];d2=u[i+1]-u[i]
        A[r,i-1]=-1/d1;A[r,i]=1/d1+1/d2;A[r,i+1]=-1/d2;r+=1
    G=np.log(np.sin(th[1:]/2)) # a' tan(th/2) = 2 da/dlog sin... : slope of a w.r.t. log sin(th/2) nondecreasing
    a=lambda i:1/t[i]
    for i in range(2,n):
        d1=G[i-1]-G[i-2];d2=G[i]-G[i-1]
        A[r,i-1]=-a(i-1)/d1;A[r,i]=a(i)/d1+a(i)/d2;A[r,i+1]=-a(i+1)/d2;r+=1
    A=A[:r].tocsr();b=b[:r]
    S=A.copy();
    import scipy.sparse as sp
    D=sp.diags(1/abs(S).max(axis=1).toarray().ravel());S=D@S
    Aeq=lil_matrix((2,n+1));Aeq[0,n]=1;beq=[0,1]
    if mode=='sigma': # last slope da/dlog sin = -8 sigma
        Aeq[1,n-1]=-a(n-1)/(G[-1]-G[-2]);beq[1]=-8
    else:
        x=np.sqrt(2)-1;j=int(np.searchsorted(t,x));w=(x-t[j-1])/(t[j]-t[j-1])
        Aeq[1,j-1]=(1-w)/x;Aeq[1,j]=w/x
    c=np.zeros(n+1);c[0]=4
    R=linprog(c,A_ub=S,b_ub=b,A_eq=Aeq.tocsr(),b_eq=beq,bounds=(0,None),method='highs');return R.fun,R.status
for n in (200,400,800): print(n,'kappa/sigma',run('sigma',n),'kappa/a(pi/2)',run('a',n))
