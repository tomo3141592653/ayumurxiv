import json, xsec
xsec.ZLO=0.5
for rel in (False,2.0):
    r=xsec.run(400.0,X0=48,hold=True,level=True,release=rel,N=1500,zhi=1.1,k=16.0)
    print(json.dumps(dict(release=rel,sig_hit=round(r['sig_hit'],2),crash_far=round(r['sig_crash_far'],2),crash_rq=r['crash_rq'],crash_xq=r['crash_xq'])),flush=True)
