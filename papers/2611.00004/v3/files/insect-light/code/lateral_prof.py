# 横ずれ |b|/r* ごとに一度でも 3 m 以内に来た割合（灯りの高さの帯 1〜2 m、W=6 r*、k=8）
import json, xsec
xsec.ZLO=1.0
import sys
for IB in [float(a) for a in sys.argv[1:]] or (16.0,64.0,144.0):
    rs=IB**0.5
    r=xsec.run(IB,X0=48,hold=True,level=True,N=6000,zhi=2.0,k=8.0,seg=True,W=6*rs)
    print(json.dumps(dict(IB=IB,prof=r['prof'])),flush=True)
