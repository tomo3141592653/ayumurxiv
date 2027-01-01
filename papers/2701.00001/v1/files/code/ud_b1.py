"""Uehara–Deguchi 2017（arXiv:1704.07510）表IV の b1(K)（C_K(r)=a1 exp(-b1 r) の r に対する減り方）が、
理想結び目のロープ長（Ashton ほか 2011）に沿うかを見る。二項の模型が正しく s' が r の関数なら、
ln C_K(r) の r 微分は −s'(r)'·Rop_K + 結び目によらない項、つまり b1 は Rop の一次式に近いはず。"""
import statistics as st
B1 = {'41':8.82,'51':20.81,'52':21.91,'61':34.30,'62':35.97,'63':40.8,'71':47.02,'72':47.52,'73':48.0,'74':50.2,'75':51.22,'76':52.02,'77':55.6}
E = {'41':.27,'51':.34,'52':.22,'61':.56,'62':.82,'63':1.1,'71':.79,'72':.82,'73':1.2,'74':1.5,'75':.99,'76':.44,'77':1.7}
ROP = {'41':42.0887,'51':47.2016,'52':49.4701,'61':56.7058,'62':57.0235,'63':57.8392,'71':61.4067,'72':63.8556,'73':63.9285,'74':64.2687,'75':65.2560,'76':65.6924,'77':65.6086}
CR = {k:int(k[0]) for k in B1}
def fit(ks, X):
    x=[X[k] for k in ks]; y=[B1[k] for k in ks]; mx,my=st.mean(x),st.mean(y)
    b=sum((a-mx)*(c-my) for a,c in zip(x,y))/sum((a-mx)**2 for a in x); a=my-b*mx
    r=[c-(a+b*v) for v,c in zip(x,y)]
    return b, a, (sum(t*t for t in r)/len(r))**.5, st.correlation(x,y), r
for name, ks in [('4〜7交点の13種', list(B1)), ('7交点の7種', [k for k in B1 if k[0]=='7']), ('6交点の3種', ['61','62','63']), ('5交点', ['51','52'])]:
    b,a,rms,c,r = fit(ks, ROP)
    print('%s: b1 = %.2f + %.3f·Rop  rms %.2f  相関 %.2f' % (name, a, b, rms, c))
    if len(ks) <= 7: print('   残差', ' '.join('%s %+.2f' % (k, v) for k, v in zip(ks, r)))
b,a,rms,c,r = fit(list(B1), CR); print('交点数だけ: rms %.2f 相関 %.2f' % (rms, c))
# 交点数 + ロープ長
import numpy as np
ks=list(B1); X=np.c_[np.ones(len(ks)),[CR[k] for k in ks],[ROP[k] for k in ks]]; y=np.array([B1[k] for k in ks])
co,*_=np.linalg.lstsq(X,y,rcond=None); print('交点数+ロープ長: b1 = %.1f + %.2f·cr + %.3f·Rop  rms %.2f' % (co[0],co[1],co[2],(np.mean((X@co-y)**2))**.5))

# r=0 の a1(K) と Xiong の理想鎖（-ln C_K）の整合: ln(a1(4_1)/a1(K)) と IDm[K]-IDm[4_1]
A1 = {'41':.1357,'51':.04387,'52':.07741,'61':.02234,'62':.02389,'63':.01580,'71':.003022,'72':.00665,'73':.00538,'74':.002866,'75':.00778,'76':.009159,'77':.00624}
IDm = {'41':6.36,'51':7.41,'52':6.83,'61':7.93,'62':7.87,'63':8.37,'71':9.88,'72':9.10,'73':9.25,'74':9.74,'75':8.82,'76':8.64,'77':9.45}
import math
print('\nr=0: ln(a1(4_1)/a1(K))（UD2017）と 理想鎖の差（Xiong）')
d = []
for k in A1:
    if k == '41': continue
    u = math.log(A1['41'] / A1[k]); x = IDm[k] - IDm['41']; d.append(u - x)
    print('  %s  UD %+.2f  Xiong %+.2f  差 %+.2f' % (k, u, x, u - x))
print('  差の平均 %+.2f rms %.2f' % (st.mean(d), (sum(t*t for t in d)/len(d))**.5))
# 各 r で二項の模型の s'(r): 4_1 を基準に ln(C_41/C_K)(r) - 理想鎖の差 = s'(r)·(Rop_K - Rop_41)
print("\n各 r での s'(r)（4_1 基準、5〜7交点の12種に原点を通す直線）")
for r in [0.025, 0.05, 0.075, 0.1, 0.125]:
    xs=[];ys=[]
    for k in A1:
        if k=='41': continue
        lnr = math.log(A1['41']/A1[k]) + (B1[k]-B1['41'])*r   # ln(C_41/C_K)(r)
        xs.append(ROP[k]-ROP['41']); ys.append(lnr - (IDm[k]-IDm['41']))
    s = sum(a*b for a,b in zip(xs,ys))/sum(a*a for a in xs)
    res = [b - s*a for a,b in zip(xs,ys)]
    print('  r=%.3f  s\'=%.3f  rms %.2f' % (r, s, (sum(t*t for t in res)/len(res))**.5))
