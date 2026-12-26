"""Z_4 on small planes in the limit of vanishing coupling in the plane: random starts and Nelder-Mead over symmetric Wilson couplings,
minimum of D for charge 1 over all pairs of regions (50 s per shape). usage: search_small.py 1x3 | 1x4 | 2x2 | 2x3"""
import sys,itertools,numpy as np,time
from charge_ssa import worst
from scipy.optimize import minimize
def LW(n,E,t,q=1):
    k=np.arange(4);d=(k[:,None]-k[None])%4;v=np.ones((4,)*n);sh=lambda x,*a:x.reshape([4 if i in a else 1 for i in range(n)])
    for (i,j),x in zip(E,t):
        h=np.array([1,x,x*x,x]);v=v*(sh(h,i) if j==n else sh(h[d],i,j))
    L=np.empty((2,)*n)
    for A in itertools.product((0,1),repeat=n):L[A]=np.log((v*np.roll(v,[-q*a for a in A],range(n))).sum())
    return L
name=sys.argv[1];rng=np.random.default_rng(0)
Lx,Ly=map(int,name.split('x'));n=Lx*Ly
E=[(x*Ly+y,(x+1)*Ly+y) for x in range(Lx-1) for y in range(Ly)]+[(x*Ly+y,x*Ly+y+1) for x in range(Lx) for y in range(Ly-1)]+[(i,n) for i in range(n)]
f=lambda x:worst(LW(n,E,1/(1+np.exp(-x))))[0]
best=(1,);t0=time.time()
while time.time()-t0<50:
    x=rng.uniform(-4,4,len(E));r=minimize(f,x,method='Nelder-Mead',options=dict(maxiter=400 if n<6 else 60))
    if r.fun<best[0]:best=(r.fun,r.x)
t=1/(1+np.exp(-best[1]));print(name,"%.3e"%best[0],{e:float("%.3g"%b) for e,b in zip(E,t)},worst(LW(n,E,t))[1:],"q2 min %.1e"%worst(LW(n,E,t,2))[0])
