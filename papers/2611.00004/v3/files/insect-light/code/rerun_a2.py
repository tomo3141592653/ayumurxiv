# その2: 速さを変えた厚い層の傾き（slope_v と同じ条件）と、層の上端を変えた σ の速さ依存（fscan_v と同じ条件、上端 6・12・24 m）を (a) でも
import json, math, xsec
for v in (0.75,3.0):
    s={}
    for IB in (4.0,64.0):
        r=xsec.run(IB,X0=48,hold=True,level=True,N=3000,zhi=40.0,k=8.0,seg=True,speed=v); s[IB]=r
    print(json.dumps(dict(kind='slope_v',speed=v,total4=round(s[4.0]['sig_total'],2),total64=round(s[64.0]['sig_total'],2),ever4=round(s[4.0]['sig_ever'],2),ever64=round(s[64.0]['sig_ever'],2),slope_total=round(math.log(s[64.0]['sig_total']/s[4.0]['sig_total'])/math.log(16),3))),flush=True)
for v in (0.75,1.5,3.0):
    for zh in (6.0,12.0,24.0):
        r=xsec.run(64.0,X0=48,hold=True,level=True,N=3000,zhi=zh,k=8.0,seg=True,speed=v)
        print(json.dumps(dict(kind='fscan_v',speed=v,zhi=zh,total=round(r['sig_total'],2),ever=round(r['sig_ever'],2))),flush=True)
