# 灯りと同じ高さを、まっすぐ（ゆらぎ0）灯りの横を通り過ぎる虫。最接近の予定距離 b ごとに捕まるか
# 予想: 捕まる境界 b_c は √(I/空) に比例（灯りの傾きが一定の閾値を超えるかで決まる）
import numpy as np
G=9.8; DT=0.002
def caught(I, bs, dz=0.0, sky=1.0, k=8.0, speed=1.5, T=14.0):
    N=len(bs); L=np.array([0,0,1.5])
    p=np.column_stack([np.full(N,-8.0),bs,np.full(N,1.5+dz)]); f=np.tile([1.0,0,0],(N,1)); u=np.tile([0,0,1.0],(N,1)); v=f*speed
    crashed=np.zeros(N,bool); revs=np.zeros(N); angp=np.arctan2(p[:,1],p[:,0])
    for s in range(int(T/DT)):
        d=L-p; r=np.linalg.norm(d,axis=1,keepdims=True)+1e-3
        b=np.tile([0,0,sky],(N,1))+I*d/r**3; bh=b/np.linalg.norm(b,axis=1,keepdims=True)
        u=u+k*DT*(bh-(bh*u).sum(1,keepdims=True)*u); u/=np.linalg.norm(u,axis=1,keepdims=True)
        f=f-(f*u).sum(1,keepdims=True)*u; f/=np.linalg.norm(f,axis=1,keepdims=True)
        acc=G*u-np.array([0,0,G])+3.0*(speed*f-v); live=~crashed
        v=np.where(live[:,None],v+acc*DT,0); p=p+v*DT; crashed|=live&(p[:,2]<=0); p[:,2]=np.maximum(p[:,2],0)
        ang=np.arctan2(p[:,1],p[:,0]); dA=(ang-angp+np.pi)%(2*np.pi)-np.pi; revs+=np.where(live&(r[:,0]<3),dA,0)/(2*np.pi); angp=ang
    return crashed|(np.abs(revs)>=1), crashed
bs=np.arange(0.02,6.0,0.04)
for I in (0.5,1,2,4,8,16):
    c,cr=caught(I,bs)
    idx=np.where(c)[0]; bc=bs[idx].max() if len(idx) else 0
    print(f'I/空={I:4}: 捕まる b の最大 {bc:.2f}m（√(I/空)={np.sqrt(I):.2f}）、捕まる b の数 {c.sum()}/{len(bs)}、落ちる {cr.sum()}',flush=True)
