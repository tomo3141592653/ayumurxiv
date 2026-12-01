# H/r* が小さい側のばらつきの切り分け: H/r*=0.125 で k と r* を分ける（一度でも 3 m 以内、線分判定）
import json, xsec, math
for IB,zh,k in ((400.0,3.0,8.0),(400.0,3.0,16.0),(64.0,1.5,16.0)):
    r=xsec.run(IB,X0=48,hold=True,level=True,N=3000,zhi=zh,k=k,seg=True); rs=math.sqrt(IB)
    print(json.dumps(dict(IB=IB,zhi=zh,k=k,H_over_rs=round((zh-0.5)/rs,3),sig_ever=round(r['sig_ever'],2),F=round(r['sig_ever']/rs**2,3),sig_per_H=round(r['sig_ever']/(zh-0.5),1),n_ever=r['n_ever'])),flush=True)
