# 横の到達が旋回の速さ k によるか: I/B=64、灯りの高さの帯（1〜2 m）、W=4,6 r*
import json, xsec
xsec.ZLO=1.0
IB=64.0; rs=8.0
for k in (4.0,16.0):
    for f in (4.0,6.0):
        r=xsec.run(IB,X0=48,hold=True,level=True,N=2000,zhi=2.0,k=k,seg=True,W=f*rs)
        print(json.dumps(dict(IB=IB,k=k,W_over_rs=f,sig_ever=round(r['sig_ever'],2),n_ever=r['n_ever'])),flush=True)
