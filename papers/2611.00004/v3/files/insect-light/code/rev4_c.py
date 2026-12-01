# 査読4回目 分析2: 種を変えた反復（厚い層、k=8、I/B=4 と 64、N=3000、線分判定あり）
import json, xsec
for sd in (11,12,13,14,15):
    v={}
    for I in (4.0,64.0):
        r=xsec.run(I,X0=48,hold=True,level=True,N=3000,zhi=40.0,k=8.0,seg=True,seed=sd); v[I]=r
    print(json.dumps(dict(seed=sd,ever4=round(v[4.0]['sig_ever'],2),ever64=round(v[64.0]['sig_ever'],2),hit4=round(v[4.0]['sig_hit'],2),hit64=round(v[64.0]['sig_hit'],2),n_ever4=v[4.0]['n_ever'],n_ever64=v[64.0]['n_ever'])),flush=True)
