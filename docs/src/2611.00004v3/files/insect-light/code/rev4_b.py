# 査読4回目 分析3: 時間刻みの依存（I/B=64、厚い層、k=16、N=1500、線分判定あり）
import json, xsec
for dt in (0.004,0.002,0.001):
    xsec.DT=dt
    r=xsec.run(64.0,X0=48,hold=True,level=True,N=1500,zhi=40.0,k=16.0,seg=True)
    print(json.dumps(dict(dt=dt,sig_hit=round(r['sig_hit'],2),sig_ever=round(r['sig_ever'],2),sig_total=round(r['sig_total'],2),crash_near=round(r['sig_crash_near'],2),n_hit=r['n_hit'],n_ever=r['n_ever'])),flush=True)
