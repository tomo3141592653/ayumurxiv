# 査読5回目 分析2: 新月/満月比の 95% 区間（二項、対数近似）。n が無い計算は n = σ N / A で戻す
import math, json
def A(IB,zlo,zhi): W=6*math.sqrt(IB)+3; return 2*W*(zhi-zlo)
def ci(sn,An,sf,Af,N=3000,nn=None,nf=None):
    nn=nn if nn is not None else round(sn*N/An); nf=nf if nf is not None else round(sf*N/Af)
    r=sn/sf; se=math.sqrt(1/nn-1/N+1/nf-1/N); return nn,nf,r,r*math.exp(-1.96*se),r*math.exp(1.96*se)
rows=[
 ('開けた場所 薄い層 一度でも',151.29,A(400,0.5,3),25.57,A(3.2,0.5,3),738,1117),
 ('開けた場所 厚い層 一度でも',2140.98,A(400,0.5,40),38.33,A(3.2,0.5,40),661,106),
 ('薄い層 Rcなし 終了時',160.11,A(400,0.5,3),25.11,A(3.2,0.5,3),None,None),
 ('薄い層 Rc10 終了時',113.16,A(400,0.5,3),19.84,A(3.2,0.5,3),None,None),
 ('薄い層 Rc5 終了時',80.36,A(400,0.5,3),16.69,A(3.2,0.5,3),None,None),
 ('薄い層 Rc2 終了時',46.33,A(400,0.5,3),11.22,A(3.2,0.5,3),None,None),
 ('帯0.5-2.5 灯り1.5 到達',88.07,A(400,0.5,2.5),13.51,A(3.2,0.5,2.5),None,None),
 ('帯3-5 灯り1.5 到達',219.27,A(400,3,5),3.15,A(3.2,3,5),None,None),
 ('帯3-5 灯り4 到達',140.88,A(400,3,5),13.51,A(3.2,3,5),None,None),
]
for lab,sn,An,sf,Af,nn,nf in rows:
    n1,n2,r,lo,hi=ci(sn,An,sf,Af,nn=nn,nf=nf)
    print(f"{lab}: N=3000 新月 n={n1} A={An:.0f} / 満月 n={n2} A={Af:.1f} 比 {r:.1f}（95% {lo:.1f}〜{hi:.1f}）")
# 満月 0 の参考下限: 新月側も下側 95% にとる
for lab,sn,An in (('帯7-9 灯り1.5 元の版',213.53,A(400,7,9)),):
    nn=round(sn*3000/An); se=math.sqrt(1/nn-1/3000); new_lo=sn*math.exp(-1.96*se); full_up=A(3.2,7,9)*3/3000
    print(f"{lab}: 新月 n={nn}、満月 0/3000。新月を点推定に固定した参考下限 {sn/full_up:.0f}、新月の下側 95% を使うと {new_lo/full_up:.0f}")
