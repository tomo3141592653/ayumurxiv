# 見通し Rc ごとの新月/満月比を「灯りの近くに来る量」（sig_total、判定 3 m）と到達の両方で（低い層 0.5–3 m、k=16、元の版）
import json, xsec
for Rc in (None,10.0,5.0,2.0):
    o={}
    for lab,I in (('new',400.0),('full',3.2)):
        r=xsec.run(I,X0=48,hold=True,level=True,N=3000,zhi=3.0,k=16.0,Rc=Rc); o[lab]=(r['sig_total'],r['sig_hit'])
    print(json.dumps(dict(Rc=Rc,tot_new=round(o['new'][0],2),tot_full=round(o['full'][0],2),ratio_tot=round(o['new'][0]/o['full'][0],2),ratio_hit=round(o['new'][1]/o['full'][1],2))),flush=True)
