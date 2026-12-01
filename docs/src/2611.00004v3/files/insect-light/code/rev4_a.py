# 査読4回目 分析1: 一度でも灯りから 3 m 以内に入った量（sig_ever、線分判定あり）。厚い層の傾き、月比、収束
import json, xsec
def out(tag,r): print(json.dumps(dict(tag=tag,I=r['I'],sig_ever=round(r['sig_ever'],2),sig_total=round(r['sig_total'],2),sig_hit=round(r['sig_hit'],2),n_ever=r['n_ever'],n_hit=r['n_hit'],N=r['N'],still=round(r['still'],3))),flush=True)
for I in (4.0,16.0,64.0,400.0):
    out('厚い層k8',xsec.run(I,X0=48,hold=True,level=True,N=3000,zhi=40.0,k=8.0,seg=True))
for zh,lab in ((3.0,'薄い層k16'),(40.0,'厚い層k16')):
    for I in (3.2,400.0):
        out(lab,xsec.run(I,X0=48,hold=True,level=True,N=3000,zhi=zh,k=16.0,seg=True))
out('厚い層k8_時間1.5',xsec.run(400.0,X0=48,Tx=3.0,hold=True,level=True,N=3000,zhi=40.0,k=8.0,seg=True))
out('厚い層k8_開始2倍',xsec.run(400.0,X0=96,hold=True,level=True,N=3000,zhi=40.0,k=8.0,seg=True))
