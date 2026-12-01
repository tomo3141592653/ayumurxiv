# 灯りの近くで高さ制御を弱めた版（重み w²）で、厚い層 0.5–40 m・k=16 の σ（到達）。傾きと新月(400)/満月(3.2)比を元の版と比べる
import json, xsec
for I in (3.2,4.0,64.0,400.0):
    for rel in (2.0,):
        r=xsec.run(I,X0=48,hold=True,level=True,release=rel,N=3000,zhi=40.0,k=16.0)
        print(json.dumps(dict(I=I,release=rel,sig_hit=round(r['sig_hit'],2),crash_near=round(r['sig_crash_near'],2),crash_far=round(r['sig_crash_far'],2),still=round(r['still'],3))),flush=True)
