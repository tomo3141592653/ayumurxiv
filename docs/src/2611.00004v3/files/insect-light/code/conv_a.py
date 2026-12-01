# 英語版の査読2回目（11/10）分析: 主の数え方 (a)（終了時の判定）が計算を打ち切る時刻に左右されないか。
# 弱い灯り・満月・速い虫の条件で、基準・開始距離 X0×2・追跡時間×1.5 を比べ、(a) を到達・灯りのそばの落下・残留に分けて出す。k=16（月の比の計算と同じ）
import json, sys, xsec
conds={'A':[('帯0.5-2.5 満月 v3',0.5,2.5,3.2,3.0),('帯0.5-2.5 満月 v1.5',0.5,2.5,3.2,1.5)],
       'B':[('帯3-5 満月 v1.5',3.0,5.0,3.2,1.5),('帯3-5 満月 v3',3.0,5.0,3.2,3.0)],
       'C':[('厚い層 I/B=4 v3 k8',0.5,40.0,4.0,3.0),('帯0.5-2.5 新月 v3',0.5,2.5,400.0,3.0)]}[sys.argv[1]]
for lab,lo,hi,I,v in conds:
    xsec.ZLO=lo; k=8.0 if 'k8' in lab else 16.0
    for tag,kw in (('基準',dict(X0=48)),('X0×2',dict(X0=96)),('時間×1.5',dict(X0=48,Tx=3.0))):
        r=xsec.run(I,hold=True,level=True,N=3000,zhi=hi,k=k,seg=True,speed=v,**kw)
        print(json.dumps(dict(cond=lab,run=tag,total=round(r['sig_total'],2),hit=round(r['sig_hit'],2),crash_near=round(r['sig_crash_near'],2),stay=round(r['sig_stay'],2),ever=round(r['sig_ever'],2),still=round(r['still'],3)),ensure_ascii=False),flush=True)
