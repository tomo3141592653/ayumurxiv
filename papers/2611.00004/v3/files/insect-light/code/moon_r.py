# 月の比が判定の距離 R にどれだけよるか（(a) 終了時の判定、地面近くの層 0.5–3 m、開けた場所、k=16）。灯り無しの σ0 も R ごとに
import json, xsec
xsec.ZLO=0.5
for R in (1.0,2.0,3.0,5.0):
    o={}
    for lab,I in (('new',400.0),('full',3.2),('none',0.0)):
        o[lab]=xsec.run(I,X0=48,hold=True,level=True,N=3000,zhi=3.0,k=16.0,seg=True,near_r=R,W=(None if I>0 else 20.0))
    print(json.dumps(dict(R=R,new_total=round(o['new']['sig_total'],2),full_total=round(o['full']['sig_total'],2),ratio_total=round(o['new']['sig_total']/max(o['full']['sig_total'],1e-9),2),sig0_ever=round(o['none']['sig_ever'],2),new_hit=round(o['new']['sig_hit'],2),full_hit=round(o['full']['sig_hit'],2))),flush=True)
