# 厚い層（0.5–40 m、k=8、一度でも 3 m 以内）の I/B=4→64 の傾きが飛ぶ速さによるか（v=1.5 は種5本で 0.84）
import json, math, xsec
for v in (0.75,3.0):
    s={}
    for IB in (4.0,64.0):
        r=xsec.run(IB,X0=48,hold=True,level=True,N=3000,zhi=40.0,k=8.0,seg=True,speed=v); s[IB]=r['sig_ever']
    print(json.dumps(dict(speed=v,sig4=round(s[4.0],2),sig64=round(s[64.0],2),slope=round(math.log(s[64.0]/s[4.0])/math.log(16),3))),flush=True)
