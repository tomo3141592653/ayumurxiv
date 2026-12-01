# 遠くから流れてくる虫のうち、灯りに捕まる（落ちる・1周以上回る）割合が I/空 にどう比例するか
# 予想: 半径 r*=√(I/空)。飛ぶ層（高さ0.5〜3m）が r* より厚ければ捕獲∝r*²∝I/空（Bowden の模型）、
#       薄ければ断面が r* に比例して捕獲∝√(I/空)。今の層は2.5mなので、I/空が小さい側で傾き1、大きい側で0.5に近づく
import numpy as np, sys
G=9.8; DT=0.004; R=8.0
def run(I, sky=1.0, k=8.0, N=3000, T=16.0, speed=1.5, seed=1, noise=0.5, mode='end'):
    rng=np.random.default_rng(seed); L=np.array([0,0,1.5])
    a=rng.uniform(0,2*np.pi,N); p=np.column_stack([R*np.cos(a),R*np.sin(a),rng.uniform(0.5,3.0,N)])
    # 内向きの半平面に、一様な流れになるよう cos の重みで向きを振る
    off=np.arcsin(rng.uniform(-1,1,N)); h=a+np.pi+off
    f=np.column_stack([np.cos(h),np.sin(h),np.zeros(N)]); u=np.tile([0,0,1.0],(N,1)); v=f*speed
    crashed=np.zeros(N,bool); gone=np.zeros(N,bool); revs=np.zeros(N); angp=np.arctan2(p[:,1],p[:,0])
    for s in range(int(T/DT)):
        d=L-p; r=np.linalg.norm(d,axis=1,keepdims=True)+1e-3
        b=np.tile([0,0,sky],(N,1))+I*d/r**3; bh=b/np.linalg.norm(b,axis=1,keepdims=True)
        u=u+k*DT*(bh-(bh*u).sum(1,keepdims=True)*u); u/=np.linalg.norm(u,axis=1,keepdims=True)
        f=f+noise*np.sqrt(DT)*rng.standard_normal((N,3)); f-=(f*u).sum(1,keepdims=True)*u; f/=np.linalg.norm(f,axis=1,keepdims=True)
        acc=G*u-np.array([0,0,G])+3.0*(speed*f-v)
        live=~(crashed|gone); v=np.where(live[:,None],v+acc*DT,0); p=p+v*DT
        crashed|=live&(p[:,2]<=0); p[:,2]=np.maximum(p[:,2],0)
        gone|=live&(np.hypot(p[:,0],p[:,1])>R+0.5)
        ang=np.arctan2(p[:,1],p[:,0]); dA=(ang-angp+np.pi)%(2*np.pi)-np.pi
        revs+=np.where(live&(r[:,0]<3),dA,0)/(2*np.pi); angp=ang
    near_end=~crashed&~gone&(np.linalg.norm(p-L,axis=1)<2.0)
    if mode=='revs': caught=crashed|(np.abs(revs)>=1)
    else: caught=crashed|near_end   # 終わりに灯りから2m以内にいる、または落ちた
    return caught.mean(), crashed.mean()
Is=[0.25,0.5,1,2,4,8,16,32]
for seed in (1,2):
    prev=None
    for I in Is:
        c,cr=run(I,seed=seed)
        sl='' if prev is None or prev==0 or c==0 else f' 傾き {np.log(c/prev)/np.log(2):.2f}'
        print(f'seed{seed} I/空={I:5}: 捕まる {c:.3f}（落ちる {cr:.3f}）{sl}',flush=True); prev=c
