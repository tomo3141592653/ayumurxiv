"""線形化の問題で、C_1=...=C_N=0 なのにどれだけ大きなずれが残れるか（線形計画）。使い方: extremal_linear.py N ...
|q|<=min(x^2,e^-x), |q'|<=min(x,e^-x)、q は折れ線。max_x0 max q(x0) と max Y(x0) を N ごとに出す。
C_l = int q N_l dx, N_l=-sinh^3 P'Q'。N_l は高精度で直交化してから倍精度の制約にする。"""
import sys, numpy as np, mpmath as mp
import scipy.sparse as sp
from scipy.optimize import linprog
mp.mp.dps=60
n=560; X=9.; e=X*np.linspace(0,1,n+1)**1.3   # 節点
gx=np.array([-1,1])/np.sqrt(3)
def funcs(L,x):                               # N_1..N_L を x で（mp）
    z=mp.cosh(x); s=mp.sinh(x); mp.mp.dps=int(60+2.2*float(x)*L/2.3+L)
    z=mp.cosh(mp.mpf(x)); s=mp.sinh(mp.mpf(x)); P=[mp.mpf(1),z]; Q=[mp.log((z+1)/(z-1))/2]; Q.append(z*Q[0]-1)
    for l in range(1,L): P.append(((2*l+1)*z*P[l]-l*P[l-1])/(l+1)); Q.append(((2*l+1)*z*Q[l]-l*Q[l-1])/(l+1))
    o=[-s**3*(l*(z*P[l]-P[l-1])/s**2)*(l*(z*Q[l]-Q[l-1])/s**2) for l in range(1,L+1)]
    mp.mp.dps=60; return [+v for v in o]
def rows(L):                                  # 折れ線の基底との積分 -> (L,n+1) の mp 行列
    A=[[mp.mpf(0)]*(n+1) for _ in range(L)]
    for i in range(n):
        h=e[i+1]-e[i]
        for g in gx:
            t=(1+g)/2; f=funcs(L,e[i]+t*h)
            for l in range(L): A[l][i]+=f[l]*(h/2*(1-t)); A[l][i+1]+=f[l]*(h/2*t)
    return A
if __name__=='__main__':
    Ns=[int(v) for v in sys.argv[1:]]; A=rows(max(Ns)); w=np.maximum(np.minimum(e**2,np.exp(-e)),1e-14); W=[mp.mpf(v) for v in w]; B=[]
    for a in A:                               # 未知数 q/w での直交化（2回）
        v=[x*y for x,y in zip(a,W)]
        for _ in (0,1):
            for b in B: c=mp.fdot(v,b); v=[x-c*y for x,y in zip(v,b)]
        c=mp.sqrt(mp.fdot(v,v)); B.append([x/c for x in v])
    B=np.array([[float(x) for x in b] for b in B]); h=np.diff(e); m=np.minimum(e[1:],np.exp(-e[1:]))
    G=(sp.diags(1/(h*m))@(sp.eye(n,n+1,k=1)-sp.eye(n,n+1)))@sp.diags(w); G=sp.vstack([G,-G]).tocsr()
    T=np.zeros((n+1,n+1)); 
    for i in range(n): T[i+1]=T[i]; T[i+1,i]+=h[i]/2*w[i]; T[i+1,i+1]+=h[i]/2*w[i+1]
    xs=[.3]+[round(.5+.1*i,1) for i in range(26)]+[3.5,4,4.5,5]
    for N in Ns:
        q=[];Y=[]
        for x0 in xs:
            i=int(np.argmin(abs(e-x0))); c=np.zeros(n+1); c[i]=w[i]
            for c,o in ((c,q),(T[i],Y)):
                k=np.abs(c).max(); r=linprog(-c/k,A_ub=G,b_ub=np.ones(2*n),A_eq=B[:N],b_eq=np.zeros(N),bounds=(-1,1),method='highs'); o.append(-r.fun*k if r.status==0 else np.nan)
        print(N,'N*q',np.round(N*np.array(q),3),'max',round(N*np.nanmax(q),3)); print('  N*Y',np.round(N*np.array(Y),3),'max',round(N*np.nanmax(Y),3),flush=True)
    print('x0',xs)
