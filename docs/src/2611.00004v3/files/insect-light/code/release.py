# Truxa & Fiedler 2012 と比べる: 灯りから水平距離 d、高さ 1〜2 m、向きばらばらで放した虫が T 秒以内に捕獲球(RC)に入る割合 P(d)
# 運動は xsec.py の level 版（高さを保つ）と同じ。進みたい方角は持たせない（course=0、放された直後の虫）
import numpy as np, sys, json
G=9.8; DT=0.004; RC=0.3; LAMP=np.array([0,0,1.5])
def P(d, I, B=1.0, k=8.0, N=500, T=300.0, speed=1.5, noise=0.5, seed=1, course=0.0, taxis=0.0):
    rng=np.random.default_rng(seed); a=rng.uniform(0,2*np.pi,N)
    p=np.column_stack([d*np.cos(a),d*np.sin(a),rng.uniform(1,2,N)]); z0=p[:,2].copy()
    h=rng.uniform(0,2*np.pi,N); f=np.column_stack([np.cos(h),np.sin(h),np.zeros(N)]); v=f*speed; u=np.tile([0,0,1.0],(N,1)); cdir=f.copy()  # 進みたい方角＝放したときの向き
    hit=np.zeros(N,bool); crash=np.zeros(N,bool)
    for s in range(int(T/DT)):
        live=~(hit|crash)
        if not live.any(): break
        dd=LAMP-p; r=np.linalg.norm(dd,axis=1,keepdims=True)+1e-3
        bv=np.tile([0,0,B],(N,1))+I*dd/r**3; bh=bv/np.linalg.norm(bv,axis=1,keepdims=True)
        if taxis>0:  # 対照: 背中は真上のまま、進む向きを灯りへ回す（xsec.py の taxis と同じ）
            w=(I/r**2)/(I/r**2+B); dh=dd/r; f=f+taxis*w*DT*(dh-(dh*f).sum(1,keepdims=True)*f)
        else:
            u=u+k*DT*(bh-(bh*u).sum(1,keepdims=True)*u); u/=np.linalg.norm(u,axis=1,keepdims=True)
        f=f+course*DT*cdir+noise*np.sqrt(DT)*rng.standard_normal((N,3)); f-=(f*u).sum(1,keepdims=True)*u; f/=np.linalg.norm(f,axis=1,keepdims=True)
        thr=G*np.clip(1/np.maximum(u[:,2:3],1e-3),1,2)
        tgt=np.column_stack([speed*f[:,:2],0.5*(z0-p[:,2])])
        acc=thr*u-np.array([0,0,G])+3.0*(tgt-v)
        v=np.where(live[:,None],v+acc*DT,0); p=p+v*DT
        hit|=live&(r[:,0]<RC); crash|=live&~hit&(p[:,2]<=0); p[:,2]=np.maximum(p[:,2],0)
    near=np.linalg.norm(p-LAMP,axis=1)<3.0
    return dict(d=d,I=I,hit=float(hit.mean()),crash=float(crash.mean()),near_end=float((~(hit|crash)&near).mean()))
if __name__=='__main__':
    I=float(sys.argv[1]) if len(sys.argv)>1 else 100.0
    c=float(sys.argv[2]) if len(sys.argv)>2 else 0.0
    tx=float(sys.argv[3]) if len(sys.argv)>3 else 0.0
    SPEED=float(sys.argv[4]) if len(sys.argv)>4 else 1.5
    KK=float(sys.argv[5]) if len(sys.argv)>5 else 8.0
    for d in (2,5,10,15,20,30,40):
        r=P(d,I,k=KK,course=c,taxis=tx,speed=SPEED,T=300.0*1.5/SPEED); r['course']=c; r['taxis']=tx; r['speed']=SPEED; r['k']=KK; print(json.dumps(r),flush=True)
