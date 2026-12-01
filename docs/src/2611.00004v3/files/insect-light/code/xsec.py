# 有効捕獲断面積: 一様な流れ（+x向き、横ずれ b・高さ z が一様）で来る虫が、灯りの周りの捕獲球(半径 RC)に初めて入る確率を
# b,z で積分した面積 σ [m²]。企画レビュー(11/9 GO)の「今日の一手」: 開始距離 X0 と観測時間 T で σ が収束するか、灯りなしの対照つき。
# 運動方程式は dlr_flux.py と同じ（背中の向き u が 空(真上,明るさB)+灯り(I d/r³) の合成方向へ速さ k で回る、揚力 G u、推進は向き f へ速さ speed に緩和）
import numpy as np, sys, json
G=9.8; DT=0.004; RC=0.3; LAMP=np.array([0,0,1.5]); ZLO,ZHI=0.5,3.0
CRELAX=3.0  # 速度を目標へ寄せる緩和率 [1/s]（11/10 横の境目の見積もり d*∝(c v)^-1/2 を確かめるため外から変えられるように）
ZGAIN=0.5  # level 版で元の高さへ戻す速さ [1/s]（11/10 縦の頭打ちが制御の強さによるかを見るため外から変えられるように）
def run(I, B=1.0, k=8.0, N=4000, X0=16.0, W=None, Tx=2.0, speed=1.5, noise=0.5, seed=1, course=1.0, hold=False, level=False, zhi=None, taxis=0.0, Rc=None, Hc=None, tmax=2.0, release=False, near_r=3.0, seg=False):
    ZH=zhi or ZHI
    rng=np.random.default_rng(seed)
    rs=np.sqrt(I/B) if I>0 else 1.0
    W=W or (6*rs+3)                          # 横ずれの幅 ±W
    b=rng.uniform(-W,W,N); z=rng.uniform(ZLO,ZH,N)
    p=np.column_stack([-X0*np.ones(N),b,z]); z0=z.copy(); f=np.tile([1.0,0,0],(N,1)); v=f*speed; u=np.tile([0,0,1.0],(N,1))
    T=Tx*X0/speed+8.0                              # 灯りを通り過ぎてさらに走れる時間
    hit=np.zeros(N,bool); crash=np.zeros(N,bool); out=np.zeros(N,bool)
    mind=np.full(N,np.inf)  # 追跡中の灯りからの最小距離（一度でも近くに来たかの判定、査読4回目）
    for s in range(int(T/DT)):
        live=~(hit|crash|out)
        if not live.any(): break
        d=LAMP-p; r=np.linalg.norm(d,axis=1,keepdims=True)+1e-3
        Lin=r if Hc is None else r*np.clip((Hc-LAMP[2])/np.maximum(p[:,2:3]-LAMP[2],1e-6),0,1)  # 視線のうち林冠(高さHc)より下の長さ
        occ=np.exp(-Lin/Rc) if Rc else 1.0  # 木や地形で視線が遮られる確率（森の中の見える距離 Rc）
        bv=np.tile([0,0,B],(N,1))+I*occ*d/r**3; bh=bv/np.linalg.norm(bv,axis=1,keepdims=True)
        if taxis>0:
            w=(I/r**2)/(I/r**2+B); dh=d/r
            f=f+taxis*w*DT*(dh-(dh*f).sum(1,keepdims=True)*f)
        else:
            u=u+k*DT*(bh-(bh*u).sum(1,keepdims=True)*u); u/=np.linalg.norm(u,axis=1,keepdims=True)
        f=f+course*DT*np.array([1.0,0,0])+noise*np.sqrt(DT)*rng.standard_normal((N,3));  # 進みたい方角(+x)へ戻る
        f-=(f*u).sum(1,keepdims=True)*u; f/=np.linalg.norm(f,axis=1,keepdims=True)
        thr=G*np.clip(1/np.maximum(u[:,2:3],1e-3),1,tmax) if hold else G  # hold: 縦の揚力を保つよう推力を最大2Gまで上げる
        tgt=speed*f
        if level: tgt=np.column_stack([tgt[:,:2],ZGAIN*(z0-p[:,2])])  # level: 縦の速さは元の高さへ戻す制御で決める（地面の流れで高さを保つ虫）
        if level and release:  # 灯りの近く(照度の割合 wl が大きい所)では高さの制御を弱め、進む向きの縦成分に従う（Fabian 2024: 灯りの下の虫は上へ上がる）
            wl=((I*occ/r[:,0]**2)/(I*occ/r[:,0]**2+B))**float(release); tgt[:,2]=(1-wl)*tgt[:,2]+wl*speed*f[:,2]
        acc=thr*u-np.array([0,0,G])+CRELAX*(tgt-v)
        pold=p.copy()
        v=np.where(live[:,None],v+acc*DT,0); p=p+v*DT
        if seg:  # 1刻みの線分が捕獲球を横切ったか（刻みのあいだの通り抜けを拾う）
            dp=p-pold; tt=np.clip(((LAMP-pold)*dp).sum(1)/np.maximum((dp*dp).sum(1),1e-12),0,1)
            dseg=np.linalg.norm(pold+tt[:,None]*dp-LAMP,axis=1)
        else:
            dseg=r[:,0]
        mind=np.where(live,np.minimum(mind,dseg),mind)
        hit|=live&(dseg<RC)
        crash|=live&~hit&(p[:,2]<=0)
        out|=live&((p[:,0]>X0)|(np.abs(p[:,1])>W+X0))  # 灯りを過ぎて X0 先まで行った or 大きく外れた
    A=2*W*(ZH-ZLO); dl=np.linalg.norm(p-LAMP,axis=1); stay=~(hit|crash|out)&(dl<near_r)
    # 落下は灯りの近く(水平3m以内)とそれ以外に分ける
    near=np.hypot(p[:,0],p[:,1])<near_r
    _ab=np.abs(b)/rs; _ev=mind<near_r; _ed=np.arange(0,W/rs+0.25,0.25)  # 横ずれ |b|/r* ごとの来た割合（横の到達の形）
    prof=[(round(float(_ed[i]),2),int(((_ab>=_ed[i])&(_ab<_ed[i+1])).sum()),round(float(_ev[(_ab>=_ed[i])&(_ab<_ed[i+1])].mean()),3) if ((_ab>=_ed[i])&(_ab<_ed[i+1])).any() else None) for i in range(len(_ed)-1)]
    return dict(prof=prof,hold=hold,level=level,I=I,X0=X0,Tx=Tx,W=W,sig_hit=A*hit.mean(),sig_ever=A*(mind<near_r).mean(),n_hit=int(hit.sum()),n_ever=int((mind<near_r).sum()),N=N,A=A,sig_crash_near=A*(crash&near).mean(),
                sig_crash_far=A*(crash&~near).mean(),crash_rq=[round(float(q),2) for q in np.quantile(np.hypot(p[crash,0],p[crash,1]),[.1,.5,.9])] if crash.any() else [],crash_xq=[round(float(q),2) for q in np.quantile(p[crash,0],[.1,.5,.9])] if crash.any() else [],sig_stay=A*stay.mean(),sig_total=A*(hit|(crash&near)|stay).mean(),still_dq=[round(float(q),1) for q in np.quantile(dl[~(hit|crash|out)],[.1,.25,.5,.75,.9])] if (~(hit|crash|out)).any() else [],still_xq=[round(float(q),1) for q in np.quantile(p[~(hit|crash|out),0],[.1,.5,.9])] if (~(hit|crash|out)).any() else [],zhi=ZH,still=float((~(hit|crash|out)).mean()),edge=float(hit[np.abs(b)>0.8*W].mean()))
if __name__=='__main__':
    cfg=sys.argv[1] if len(sys.argv)>1 else 'conv'
    if cfg=='conv':
        for I in (0,1,4,16):
            for X0 in (8,16,32):
                for Tx in ((2.0,) if X0!=16 else (2.0,4.0)):
                    r=run(I,X0=X0,Tx=Tx); print(json.dumps({k:(round(v,4) if isinstance(v,float) else v) for k,v in r.items()}),flush=True)
    if cfg=='hold':
        for I in (0,1,4,16,64):
            for X0 in (16,32):
                r=run(I,X0=X0,hold=True); print(json.dumps({k:(round(v,4) if isinstance(v,float) else v) for k,v in r.items()}),flush=True)
    if cfg=='where':
        for I in (16,64):
            for X0 in (16,32):
                r=run(I,X0=X0,hold=True,N=2000); print(I,X0,r['crash_rq'],r['crash_xq'],flush=True)
    if cfg=='sweep':
        lv=len(sys.argv)>2 and sys.argv[2]=='level'
        for I in (0.25,1,4,16,64):
            for X0 in (16,32):
                r=run(I,X0=X0,hold=True,level=lv,N=3000); r.pop('crash_xq'); print(json.dumps({k:(round(v,4) if isinstance(v,float) else v) for k,v in r.items()}),flush=True)
    if cfg=='layer':
        for zh in (3.0,10.0,30.0):
            for I in (1,4,16,64):
                for sd in (1,2):
                    r=run(I,X0=16,hold=True,level=True,zhi=zh,N=4000 if zh<5 else 8000,seed=sd); r.pop('crash_xq'); print(json.dumps({k:(round(v,4) if isinstance(v,float) else v) for k,v in r.items()}),flush=True)
    if cfg=='kn':
        for k,nz in ((4,0.5),(16,0.5),(8,0.25),(8,1.0)):
            for I in (4,16,64):
                r=run(I,X0=16,hold=True,level=True,zhi=10.0,N=8000,k=k,noise=nz); r.pop('crash_xq'); r['k']=k; r['noise']=nz
                print(json.dumps({kk:(round(v,4) if isinstance(v,float) else v) for kk,v in r.items()}),flush=True)
    if cfg=='speed':
        # 速さを変えて k r*/v で並べる。σ/r*² が k r*/v だけで決まるなら、下がる原因は r*/v
        for sp in (0.75,1.5,3.0):
            for I in (4,16,64):
                r=run(I,X0=16,hold=True,level=True,zhi=10.0,N=6000,speed=sp); r.pop('crash_xq'); r['speed']=sp
                print(json.dumps({kk:(round(v,4) if isinstance(v,float) else v) for kk,v in r.items()}),flush=True)
    if cfg=='taxis':
        for tx in (2.0,8.0):
            for I in (1,4,16,64):
                r=run(I,X0=16,hold=True,level=True,zhi=10.0,N=6000,taxis=tx); r.pop('crash_xq'); r['taxis']=tx
                print(json.dumps({kk:(round(v,4) if isinstance(v,float) else v) for kk,v in r.items()}),flush=True)
    if cfg=='moon':
        # 新月 r*=20 m (I=400) と満月 (I=400/125=3.2) の捕獲比。層 0.5–3 m と 0.5–10 m
        for zh in (3.0,10.0):
            for I in (3.2,400.0):
                r=run(I,X0=48,hold=True,level=True,zhi=zh,N=8000); r.pop('crash_xq')
                print(json.dumps({kk:(round(v,4) if isinstance(v,float) else v) for kk,v in r.items()}),flush=True)
    if cfg=='moonconv':
        for zh in (3.0,10.0):
            r=run(400.0,X0=96,hold=True,level=True,zhi=zh,N=8000); r.pop('crash_xq')
            print(json.dumps({kk:(round(v,4) if isinstance(v,float) else v) for kk,v in r.items()}),flush=True)
    if cfg=='stilldiag':
        for zh in (3.0,10.0):
            r=run(400.0,X0=48,hold=True,level=True,zhi=zh,N=2000); print(zh,r['still'],'灯りからの距離',r['still_dq'],'x',r['still_xq'],flush=True)
    if cfg=='domain':
        # 査読(11/9 MAJOR)の指摘: 最大の r* で 横幅 W・層の上端・追跡時間を個別に広げて σ と未決着を見る
        base=dict(I=400.0,X0=48,hold=True,level=True,N=4000)
        for lab,kw in (('基準',dict(zhi=10.0)),('W×1.5',dict(zhi=10.0,W=1.5*(6*20+3))),('上端20m',dict(zhi=20.0)),('時間×1.5',dict(zhi=10.0,Tx=3.0))):
            a=dict(base); a.update(kw); r=run(**a)
            print(json.dumps(dict(lab=lab,sig_total=round(r['sig_total'],1),sig_hit=round(r['sig_hit'],1),sig_stay=round(r['sig_stay'],1),still=round(r['still'],3),edge=r['edge'])),flush=True)
    if cfg=='domain2':
        for zh in (40.0,60.0):
            r=run(400.0,X0=48,hold=True,level=True,N=4000,zhi=zh)
            print(json.dumps(dict(lab=f'上端{zh}m',sig_total=round(r['sig_total'],1),still=round(r['still'],3))),flush=True)
        r=run(3.2,X0=48,hold=True,level=True,N=4000,zhi=40.0); print(json.dumps(dict(lab='満月 上端40m',sig_total=round(r['sig_total'],1))),flush=True)
    if cfg=='hitonly':
        # 査読2回目: 到達だけの σ を、層の上端を十分高く(40 m)して I ごとに出す。新月/満月も
        for I in (3.2,4.0,16.0,64.0,400.0):
            r=run(I,X0=48 if I>=64 else 16,hold=True,level=True,N=4000,zhi=40.0)
            print(json.dumps(dict(I=I,zhi=40.0,sig_hit=round(r['sig_hit'],2),sig_crash_near=round(r['sig_crash_near'],2),sig_stay=round(r['sig_stay'],2),sig_total=round(r['sig_total'],2),still=round(r['still'],3))),flush=True)
    if cfg=='hitseeds':
        for sd in (2,3):
            for I in (4.0,16.0,64.0):
                r=run(I,X0=48 if I>=64 else 16,hold=True,level=True,N=8000,zhi=40.0,seed=sd)
                print(json.dumps(dict(seed=sd,I=I,sig_hit=round(r['sig_hit'],2),sig_total=round(r['sig_total'],2))),flush=True)
    if cfg=='hitk':
        for k in (4.0,16.0):
            for I in (4.0,64.0):
                r=run(I,X0=48 if I>=64 else 16,hold=True,level=True,N=6000,zhi=40.0,k=k)
                print(json.dumps(dict(k=k,I=I,sig_hit=round(r['sig_hit'],2),sig_total=round(r['sig_total'],2))),flush=True)
    if cfg=='moonk16':
        for zh in (3.0,40.0):
            for I in (3.2,400.0):
                r=run(I,X0=48,hold=True,level=True,N=4000,zhi=zh,k=16.0)
                print(json.dumps(dict(k=16.0,zhi=zh,I=I,sig_hit=round(r['sig_hit'],2),sig_total=round(r['sig_total'],2))),flush=True)
    if cfg=='hitk12':
        for I in (4.0,64.0):
            r=run(I,X0=48 if I>=64 else 16,hold=True,level=True,N=6000,zhi=40.0,k=12.0)
            print(json.dumps(dict(k=12.0,I=I,sig_hit=round(r['sig_hit'],2),sig_total=round(r['sig_total'],2))),flush=True)
    if cfg=='think16':
        for I in (4.0,16.0,64.0):
            r=run(I,X0=48 if I>=64 else 16,hold=True,level=True,N=6000,zhi=3.0,k=16.0)
            print(json.dumps(dict(k=16.0,zhi=3.0,I=I,sig_hit=round(r['sig_hit'],2),sig_total=round(r['sig_total'],2))),flush=True)
    if cfg=='occl':
        Rc=float(sys.argv[2]) if len(sys.argv)>2 else 10.0
        for zh in (3.0,40.0):
            for I in (3.2,400.0):
                r=run(I,X0=48,hold=True,level=True,N=4000,zhi=zh,k=16.0,Rc=Rc)
                print(json.dumps(dict(Rc=Rc,k=16.0,zhi=zh,I=I,sig_hit=round(r['sig_hit'],2),sig_total=round(r['sig_total'],2))),flush=True)
    if cfg=='canopy':
        for I in (3.2,400.0):
            r=run(I,X0=48,hold=True,level=True,N=4000,zhi=40.0,k=16.0,Rc=5.0,Hc=10.0)
            print(json.dumps(dict(Rc=5.0,Hc=10.0,k=16.0,zhi=40.0,I=I,sig_hit=round(r['sig_hit'],2),sig_total=round(r['sig_total'],2))),flush=True)
    if cfg=='bigr':
        # 新月 r*=60 m (I=3600)、満月 I=28.8。地面近く(0.5-3 m)、k=16、見える距離 Rc=5 m とRcなし
        for Rc in (5.0,None):
            for I in (28.8,3600.0):
                W=None if Rc is None else 40.0
                r=run(I,X0=120 if Rc is None else 40,hold=True,level=True,N=3000,zhi=3.0,k=16.0,Rc=Rc,W=W)
                print(json.dumps(dict(Rc=Rc,I=I,sig_hit=round(r['sig_hit'],2),edge=r['edge'],still=round(r['still'],3))),flush=True)
    if cfg=='bigr10':
        for I in (28.8,3600.0):
            r=run(I,X0=60,hold=True,level=True,N=3000,zhi=3.0,k=16.0,Rc=10.0,W=70.0)
            print(json.dumps(dict(Rc=10.0,I=I,sig_hit=round(r['sig_hit'],2),edge=r['edge'],still=round(r['still'],3))),flush=True)
    if cfg=='rcsweep':
        for Rc in (2.0,20.0,40.0):
            for I in (3.2,400.0):
                r=run(I,X0=48,hold=True,level=True,N=3000,zhi=3.0,k=16.0,Rc=Rc)
                print(json.dumps(dict(Rc=Rc,I=I,sig_hit=round(r['sig_hit'],2))),flush=True)
    if cfg=='hitns':
        # 査読2回目の残り: ゆらぎ・速さの依存を到達だけで（厚い層 0.5–40 m、k=8、I/B=4 と 64 の傾き）
        for lab,kw in (('基準',dict()),('ゆらぎ0.25',dict(noise=0.25)),('ゆらぎ1.0',dict(noise=1.0)),('速さ1.0',dict(speed=1.0)),('速さ3.0',dict(speed=3.0))):
            out=[]
            for I in (4.0,64.0):
                a=dict(I=I,X0=48,hold=True,level=True,N=3000,zhi=40.0,k=8.0); a.update(kw); r=run(**a); out.append(r['sig_hit'])
            print(json.dumps(dict(lab=lab,sig4=round(out[0],2),sig64=round(out[1],2),slope=round(float(np.log(out[1]/out[0])/np.log(16)),3))),flush=True)
    if cfg=='hitconv':
        # 査読3回目: 到達の指標で、上端拡大後の代表条件の収束（開始距離・横幅・追跡時間）。r*=60 m の条件も
        rs=20.0
        for lab,kw in (('基準',dict()),('開始距離×2',dict(X0=96)),('横幅×1.5',dict(W=1.5*(6*rs+3))),('時間×1.5',dict(Tx=3.0))):
            a=dict(I=400.0,X0=48,hold=True,level=True,N=3000,zhi=40.0,k=16.0); a.update(kw); r=run(**a)
            print(json.dumps(dict(cond='I400_厚い層_k16',lab=lab,sig_hit=round(r['sig_hit'],1),still=round(r['still'],3))),flush=True)
        for lab,kw in (('基準',dict()),('開始距離×2',dict(X0=80)),('横幅×1.5',dict(W=60.0)),('時間×1.5',dict(Tx=3.0))):
            a=dict(I=3600.0,X0=40,hold=True,level=True,N=3000,zhi=3.0,k=16.0,Rc=5.0,W=40.0); a.update(kw); r=run(**a)
            print(json.dumps(dict(cond='I3600_薄い層_Rc5',lab=lab,sig_hit=round(r['sig_hit'],1),still=round(r['still'],3))),flush=True)
