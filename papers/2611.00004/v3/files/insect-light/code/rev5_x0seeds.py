# I/B=4 厚い層 k8 で X0=96 の種 11〜13（X0=48 の種 11〜15 の反復 39.4±3.5 と比べ、開始距離の系統差か乱数かを見る）
import json, xsec
for sd in (11,12,13):
    r=xsec.run(4.0,X0=96,hold=True,level=True,N=3000,zhi=40.0,k=8.0,seg=True,seed=sd)
    print(json.dumps(dict(seed=sd,X0=96,sig_ever=round(r['sig_ever'],2),n_ever=r['n_ever'])),flush=True)
