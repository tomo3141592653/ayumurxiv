# 背中を最も明るい方へ向ける反射（DLR）だけで飛ぶ虫。点光源のまわりで orbit・invert・crash が出るか
import numpy as np
rng=np.random.default_rng(1)
G=9.8; DT=0.002
def run(light, sky=1.0, I=40.0, k=8.0, N=200, T=20.0, speed=1.5):
    # light: None か 光源位置。明るさの方向 = sky*(0,0,1) + I*(L-p)/|L-p|^3
    p=np.column_stack([rng.uniform(-3,3,N),rng.uniform(-3,3,N),rng.uniform(0.8,2.5,N)])
    u=np.tile([0,0,1.0],(N,1)); th=rng.uniform(0,2*np.pi,N)
    f=np.column_stack([np.cos(th),np.sin(th),np.zeros(N)]); v=f*speed
    crashed=np.zeros(N,bool); mind=np.full(N,9e9); inverted=np.zeros(N,bool); revs=np.zeros(N); ang_prev=None
    for s in range(int(T/DT)):
        b=np.tile([0,0,sky],(N,1))
        if light is not None:
            d=light-p; r=np.linalg.norm(d,axis=1,keepdims=True)+1e-3; b=b+I*d/r**3
            mind=np.minimum(mind,r[:,0])
        bh=b/np.linalg.norm(b,axis=1,keepdims=True)
        # u を bh へ角速度 k で回す
        u=u+k*DT*(bh-(bh*u).sum(1,keepdims=True)*u); u/=np.linalg.norm(u,axis=1,keepdims=True)
        # f は u に直交、ゆっくりさまよう
        f=f+0.5*np.sqrt(DT)*rng.standard_normal((N,3)); f-= (f*u).sum(1,keepdims=True)*u; f/=np.linalg.norm(f,axis=1,keepdims=True)
        a=G*u - np.array([0,0,G]) + 3.0*(speed*f - v)   # 揚力・重力・推進（速さ speed へ緩和）
        v=np.where(crashed[:,None],0,v+a*DT); p=p+v*DT
        hit=(p[:,2]<=0)&~crashed; crashed|=hit; p[:,2]=np.maximum(p[:,2],0)
        inverted|=(u[:,2]<0)&~crashed
        if light is not None:
            ang=np.arctan2(p[:,1]-light[1],p[:,0]-light[0])
            if ang_prev is not None: dA=(ang-ang_prev+np.pi)%(2*np.pi)-np.pi; revs+=np.where(crashed|(mind>2),0,dA)/(2*np.pi)
            ang_prev=ang
    near=mind<1.5 if light is not None else np.zeros(N,bool)
    return dict(crash=crashed.mean(),invert=inverted.mean(),near=near.mean(),orbit=(np.abs(revs)>=1).mean())
print("灯りなし（空だけ）",run(None))
print("点光源 地上1.5m",run(np.array([0,0,1.5])))
print("点光源・空なし",run(np.array([0,0,1.5]),sky=0.0))
