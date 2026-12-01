# 灯り2つの間を通る虫は裏返りが増えるか（予想: 増える。lit.md 参照）
import numpy as np
G=9.8; DT=0.002
def run(lights, I, sky=1.0, k=8.0, N=400, T=20.0, speed=1.5, seed=1):
    rng=np.random.default_rng(seed)
    p=np.column_stack([rng.uniform(-3,3,N),rng.uniform(-3,3,N),rng.uniform(0.8,2.5,N)])
    u=np.tile([0,0,1.0],(N,1)); th=rng.uniform(0,2*np.pi,N)
    f=np.column_stack([np.cos(th),np.sin(th),np.zeros(N)]); v=f*speed
    crashed=np.zeros(N,bool); inv=np.zeros(N,bool); mid=np.full(N,9e9); near=np.full(N,9e9)
    c=np.mean(lights,axis=0)
    for s in range(int(T/DT)):
        b=np.tile([0,0,sky],(N,1))
        for L in lights:
            d=L-p; r=np.linalg.norm(d,axis=1,keepdims=True)+1e-3; b=b+I*d/r**3
            near=np.minimum(near,r[:,0])
        mid=np.minimum(mid,np.linalg.norm(p-c,axis=1))
        bh=b/np.linalg.norm(b,axis=1,keepdims=True)
        u=u+k*DT*(bh-(bh*u).sum(1,keepdims=True)*u); u/=np.linalg.norm(u,axis=1,keepdims=True)
        f=f+0.5*np.sqrt(DT)*rng.standard_normal((N,3)); f-=(f*u).sum(1,keepdims=True)*u; f/=np.linalg.norm(f,axis=1,keepdims=True)
        a=G*u-np.array([0,0,G])+3.0*(speed*f-v)
        v=np.where(crashed[:,None],0,v+a*DT); p=p+v*DT
        crashed|=(p[:,2]<=0); p[:,2]=np.maximum(p[:,2],0)
        inv|=(u[:,2]<0)&~crashed
    pas=mid<0.4
    return dict(passed=int(pas.sum()),inv_pass=round(inv[pas].mean(),3) if pas.any() else None,
                inv_all=round(inv.mean(),3),crash=round(crashed.mean(),3),near1=round((near<1).mean(),3))
for seed in (1,2):
    print("seed",seed)
    print(" 灯り1つ I=40          ",run([np.array([0,0,1.5])],40,seed=seed))
    print(" 灯り2つ 1m離す 各I=20 ",run([np.array([-.5,0,1.5]),np.array([.5,0,1.5])],20,seed=seed))
    print(" 灯り2つ 1m離す 各I=40 ",run([np.array([-.5,0,1.5]),np.array([.5,0,1.5])],40,seed=seed))
    print(" 灯り2つ 2m離す 各I=40 ",run([np.array([-1,0,1.5]),np.array([1,0,1.5])],40,seed=seed))
