# 制御を弱めた版（w²）で σ = r*² F(H/r*) の頭打ちが同じ高さに出るか: I/B=64（r*=8 m）で層の上端を振る（層 0.5–zhi、k=8、一度でも 3 m 以内、線分判定）
import json, xsec, math
for zh in (3.0,6.0,12.0,24.0):
    r=xsec.run(64.0,X0=48,hold=True,level=True,N=3000,zhi=zh,k=8.0,seg=True,release=2.0)
    H=zh-0.5; rs=8.0
    print(json.dumps(dict(IB=64,zhi=zh,H_over_rs=round(H/rs,3),sig_ever=round(r['sig_ever'],2),F=round(r['sig_ever']/rs**2,3),n_ever=r['n_ever'])),flush=True)
