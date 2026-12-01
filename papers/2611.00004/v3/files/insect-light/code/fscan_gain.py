# 縦の頭打ち（約 1.4 r*）が高さを戻す制御の強さ ZGAIN によるか: I/B=64、層 0.5–zhi、k=8、v=1.5（ZGAIN=0.5 は fscan_1109.jsonl）
import json, xsec
for g in (0.25,1.0):
    xsec.ZGAIN=g
    for zh in (6.0,9.0,12.0,24.0):
        r=xsec.run(64.0,X0=48,hold=True,level=True,N=3000,zhi=zh,k=8.0,seg=True)
        H=zh-0.5
        print(json.dumps(dict(IB=64,zgain=g,zhi=zh,H_over_rs=round(H/8,3),sig_ever=round(r['sig_ever'],2),sig_per_H=round(r['sig_ever']/H,1))),flush=True)
