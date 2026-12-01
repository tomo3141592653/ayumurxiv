# 査読5回目 分析1: 主の指標（終了時判定 sig_total と一度でも sig_ever）の収束。厚い層 k=8 I/B=4、薄い層 Rc=5 k=16 の新月・満月。基準・X0×2・時間×1.5
import json, xsec
def out(tag,lab,r): print(json.dumps(dict(tag=tag,lab=lab,sig_total=round(r['sig_total'],2),sig_ever=round(r['sig_ever'],2),n_ever=r['n_ever'],N=r['N'],A=round(r['A'],1),still=round(r['still'],3))),flush=True)
for lab,kw in (('基準',dict()),('X0×2',dict(X0=96)),('時間×1.5',dict(Tx=3.0))):
    a=dict(I=4.0,X0=48,hold=True,level=True,N=3000,zhi=40.0,k=8.0,seg=True); a.update(kw); out('厚い層k8_I4',lab,xsec.run(**a))
for I,tag in ((400.0,'薄い層Rc5_新月'),(3.2,'薄い層Rc5_満月')):
    for lab,kw in (('基準',dict()),('X0×2',dict(X0=96)),('時間×1.5',dict(Tx=3.0))):
        a=dict(I=I,X0=48,hold=True,level=True,N=3000,zhi=3.0,k=16.0,Rc=5.0,seg=True); a.update(kw); out(tag,lab,xsec.run(**a))
