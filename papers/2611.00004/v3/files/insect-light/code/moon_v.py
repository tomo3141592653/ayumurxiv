# 新月/満月比が飛ぶ速さによるか（一度でも 3 m 以内、開けた場所、k=16、灯り 1.5 m）。帯 0.5–2.5 m と 3–5 m
import json, xsec
for lo,hi in ((0.5,2.5),(3.0,5.0)):
    xsec.ZLO=lo
    for v in (0.75,1.5,3.0):
        out={}
        for lab,I in (('new',400.0),('full',3.2)):
            r=xsec.run(I,X0=48,hold=True,level=True,N=3000,zhi=hi,k=16.0,seg=True,speed=v); out[lab]=(r['sig_ever'],r['n_ever'])
        print(json.dumps(dict(band=[lo,hi],speed=v,new=round(out['new'][0],2),full=round(out['full'][0],2),n_full=out['full'][1],ratio=round(out['new'][0]/max(out['full'][0],1e-9),2))),flush=True)
