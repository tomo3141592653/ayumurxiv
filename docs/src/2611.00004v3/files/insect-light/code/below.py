# 診断: 灯り(1.5 m)より下の帯だけ・上の帯だけで到達を比べる（高さを保つ制御の上下の非対称の確認）
import json, xsec
for lo,hi in ((0.5,1.1),(1.1,1.9),(1.9,3.0)):
    xsec.ZLO=lo
    r=xsec.run(400.0,X0=48,hold=True,level=True,N=1500,zhi=hi,k=16.0)
    print(json.dumps(dict(band=[lo,hi],sig_hit=round(r['sig_hit'],2),sig_stay=round(r['sig_stay'],2),sig_crash_near=round(r['sig_crash_near'],2))),flush=True)
