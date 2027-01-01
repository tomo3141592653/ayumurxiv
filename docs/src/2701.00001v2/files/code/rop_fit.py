"""普遍な比 ln(C_k/C_31)（Baiesi–Orlandini 2012 表II の平均）を、理想結び目のロープ長の差（Ashton ほか 1002.1723 表3）と SC の最短長の差で当てはめ比べる"""
import numpy as np
R={'41':22.5,'51':232,'52':150,'61':2000,'62':2200,'63':3500}
rop={'31':32.7436,'41':42.0887,'51':47.2016,'52':49.4701,'61':56.7058,'62':57.0235,'63':57.8392}
nsc={'31':24,'41':30,'51':34,'52':36,'61':40,'62':40,'63':40}
y=np.log([R[k] for k in R])
for name,x in [('ropelength',[rop[k]-rop['31'] for k in R]),('SC min length',[nsc[k]-nsc['31'] for k in R])]:
    x=np.array(x); s=(x@y)/(x@x)  # 原点を通る直線
    r=np.corrcoef(x,y)[0,1]; res=y-s*x
    print(f'{name}: slope {s:.4f}  r {r:.4f}  rms {np.sqrt((res**2).mean()):.3f}  residuals',dict(zip(R,np.round(res,2))))
