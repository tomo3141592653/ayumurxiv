# 「灯りの近くに来る量」の判定距離への依存（元の版と w² 版、厚い層 0.5–40 m、k=16、I/B=4 と 64）
import json, xsec
for rel in (False,2.0):
    for nr in (2.0,3.0,5.0):
        v=[]
        for I in (4.0,64.0):
            r=xsec.run(I,X0=48,hold=True,level=True,release=rel,N=2000,zhi=40.0,k=16.0,near_r=nr); v.append(r['sig_total'])
        import math
        print(json.dumps(dict(release=rel,near_r=nr,tot4=round(v[0],2),tot64=round(v[1],2),slope=round(math.log(v[1]/v[0])/math.log(16),3))),flush=True)
