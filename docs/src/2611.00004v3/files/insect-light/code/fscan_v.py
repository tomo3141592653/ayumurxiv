# 縦の頭打ち（約 1.4 r*）が飛ぶ速さによるか: I/B=64、層 0.5–zhi、k=8、v=0.75 と 3（v=1.5 は fscan_1109.jsonl）
import json, xsec
for v in (0.75,3.0):
    for zh in (6.0,12.0,24.0,48.0):
        r=xsec.run(64.0,X0=48,hold=True,level=True,N=3000,zhi=zh,k=8.0,seg=True,speed=v)
        H=zh-0.5; rs=8.0
        print(json.dumps(dict(IB=64,speed=v,zhi=zh,H_over_rs=round(H/rs,3),sig_ever=round(r['sig_ever'],2),sig_per_H=round(r['sig_ever']/H,1),n_ever=r['n_ever'])),flush=True)
