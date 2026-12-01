# 横の境目が飛ぶ速さ・向きのぶれによるか（I/B=64、灯りの高さの帯、W=5 r*、k=8）
import json, xsec
xsec.ZLO=1.0
IB=64.0; rs=8.0
for lab,kw in (('speed0.75',dict(speed=0.75)),('speed3',dict(speed=3.0)),('noise0',dict(noise=0.0)),('noise1',dict(noise=1.0))):
    r=xsec.run(IB,X0=48,hold=True,level=True,N=5000,zhi=2.0,k=8.0,seg=True,W=5*rs,**kw)
    print(json.dumps(dict(IB=IB,lab=lab,sig_ever=round(r['sig_ever'],2),prof=r['prof'])),flush=True)
