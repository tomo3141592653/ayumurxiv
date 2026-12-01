# その3: 速さを変えた新月/満月比（moon_v と同じ条件）を (a) でも。帯 0.5–2.5 m と 3–5 m、k=16
import json, xsec
for lo,hi in ((0.5,2.5),(3.0,5.0)):
    xsec.ZLO=lo
    for v in (0.75,1.5,3.0):
        o={}
        for lab,I in (('new',400.0),('full',3.2)):
            o[lab]=xsec.run(I,X0=48,hold=True,level=True,N=3000,zhi=hi,k=16.0,seg=True,speed=v)
        print(json.dumps(dict(band=[lo,hi],speed=v,new_total=round(o['new']['sig_total'],2),full_total=round(o['full']['sig_total'],2),ratio_total=round(o['new']['sig_total']/max(o['full']['sig_total'],1e-9),2),new_ever=round(o['new']['sig_ever'],2),full_ever=round(o['full']['sig_ever'],2))),flush=True)
