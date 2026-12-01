# 査読（英語版、11/10）分析: 灯りが無くても偶然 3 m 以内を通る虫の背景断面積 σ0（I=0）。厚い層・地面近くの層・帯
# I=0 だと r*=1 になり既定の横幅が 9 m と狭いので、W を 20 m に固定する（3 m の円より十分広い）
import json, xsec
for lab,lo,hi in (('厚い層',0.5,40.0),('地面近くの層',0.5,3.0),('帯0.5-2.5',0.5,2.5),('帯3-5',3.0,5.0)):
    xsec.ZLO=lo
    for k in (8.0,16.0):
        r=xsec.run(0.0,X0=48,hold=True,level=True,N=6000,zhi=hi,k=k,seg=True,W=20.0)
        print(json.dumps(dict(layer=lab,lo=lo,hi=hi,k=k,sig0_ever=round(r['sig_ever'],2),n_ever=r['n_ever'],sig0_total=round(r['sig_total'],2),sig0_hit=round(r['sig_hit'],3),N=r['N'],A=r['A'])),flush=True)
