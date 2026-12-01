# r* が判定の 3 m より大きい区間（I/B=16→64→400、r*=4〜20 m）の傾きが速さによるか（(a)、厚い層、k=8）。I/B=64 は rerun_a2 の値を使う
import json, xsec
for v in (0.75,3.0):
    for IB in (16.0,400.0):
        r=xsec.run(IB,X0=48,hold=True,level=True,N=3000,zhi=40.0,k=8.0,seg=True,speed=v)
        print(json.dumps(dict(speed=v,IB=IB,total=round(r['sig_total'],2),ever=round(r['sig_ever'],2))),flush=True)
