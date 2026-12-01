# 横の到達の幅: 灯りと同じ高さの帯（1〜2 m）で投入幅 W を変え、σ(W)（一度でも 3 m 以内）の頭打ちを見る。k=8
import json, xsec
xsec.ZLO=1.0
for IB in (64.0,400.0):
    rs=IB**0.5
    for f in (0.25,0.5,1.0,2.0,3.0,4.0,6.0):
        W=f*rs
        r=xsec.run(IB,X0=48,hold=True,level=True,N=2000,zhi=2.0,k=8.0,seg=True,W=W)
        print(json.dumps(dict(IB=IB,W=round(W,1),W_over_rs=f,sig_ever=round(r['sig_ever'],2),n_ever=r['n_ever'])),flush=True)
