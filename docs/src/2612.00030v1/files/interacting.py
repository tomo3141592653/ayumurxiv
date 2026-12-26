"""相互作用のある膜 Z_A=∫Π_{x∈A}dh Π_bonds e^{-V_b(h_x-h_y)} (Aの外は h=0)。4点の輪(2x2の箱)で全部の領域対の D を直に積分"""
import numpy as np, itertools
rng=np.random.default_rng(1)
x=np.linspace(-9,9,121); w=x[1]-x[0]
h=np.arange(-8,9.)
def Zs(V,U,x,w):
    n=len(x);d=x[:,None]-x[None]; z=np.argmin(abs(x)); K=[np.exp(-v(d)) for v in V]; u=[np.exp(-v(x)) for v in U]
    Z={}
    for S in itertools.product((0,1),repeat=4):
        T=[]
        for k in range(4):
            j=(k+1)%4; a=slice(None) if S[k] else slice(z,z+1); b=slice(None) if S[j] else slice(z,z+1)
            T.append((u[k][a,None]*K[k][a,b])*(w if S[k] else 1))
        Z[S]=np.trace(T[0]@T[1]@T[2]@T[3])
    return Z
def mind(Z):
    b=(9,)
    for A in Z:
        for B in Z:
            u=tuple(p|q for p,q in zip(A,B)); i=tuple(p&q for p,q in zip(A,B))
            if u==A or u==B: continue
            b=min(b,(np.log(Z[u]*Z[i]/Z[A]/Z[B]),A,B))
    return b
fam={'NG  b*sqrt(1+t^2)':lambda b:(lambda t:b*np.sqrt(1+t*t)),'|t|':lambda b:(lambda t:b*abs(t)),'gauss':lambda b:(lambda t:b*t*t/2),
     't^4':lambda b:(lambda t:b*t**4),'gauss+t^4':lambda b:(lambda t:b*(t*t/2+t**4/4))}
for name,f in fam.items():
    for lab,xx,ww in (('実数',x,w),('整数',h,1.)):
        r=min((mind(Zs([f(b) for b in 10**rng.uniform(-1,.7,4)],[f(b) for b in 10**rng.uniform(-1,.7,4)],xx,ww)) for _ in range(150)),key=lambda t:t[0])
        print(f'{name:20s}{lab} 結合150通りの最小の D = {r[0]:+.3e}',r[1:])
