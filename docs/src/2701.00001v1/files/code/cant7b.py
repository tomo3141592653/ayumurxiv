import math, numpy as np
exec(open('cant7.py').read().split("K=['7_1'")[0])
K7=['7_1','7_2','7_3','7_4','7_5','7_6','7_7']
L={k:load(k) for k in K7+['3_1','4_1']}; ns=sorted(L['3_1'])
IDm={'31':4.84,'41':6.36,'51':7.41,'52':6.83,'61':7.93,'62':7.87,'63':8.37,'71':9.88,'72':9.10,'73':9.25,'74':9.74,'75':8.82,'76':8.64,'77':9.45}
ROP={'31':32.7436,'41':42.0887,'51':47.2016,'52':49.4701,'61':56.7058,'62':57.0235,'63':57.8392,'71':61.4067,'72':63.8556,'73':63.9285,'74':64.2687,'75':65.2560,'76':65.6924,'77':65.6086}
CN={'41':22.9,'51':248,'52':156,'61':1770,'62':2050,'63':4140}
nmin=2**20
S={k:sum(L[k][n][0] for n in ns if n>=nmin) for k in L}
print('check 3_1/4_1 from anc (n>=2^20): %.1f  (paper table 22.9)'%(S['3_1']/S['4_1']))
y7={k.replace('_',''):math.log(S['3_1']/S[k]) for k in K7}
e7={k.replace('_',''):math.sqrt(1/S['3_1']+1/S[k]) for k in K7}
s=0.1876
print("ln(C_k/C_31): measured | two-term(s'=0.1876) resid | rope-only(0.323) resid")
for k in y7:
    t=IDm[k]-IDm['31']+s*(ROP[k]-ROP['31']); r=0.323*(ROP[k]-ROP['31'])
    print(k,'%.3f±%.3f | %.2f %+.2f | %.2f %+.2f'%(y7[k],e7[k],t,y7[k]-t,r,y7[k]-r))
allk={**{k:math.log(v) for k,v in CN.items()},**y7}
ks=list(allk); y=np.array([allk[k] for k in ks]); i=np.array([IDm[k]-IDm['31'] for k in ks]); x=np.array([ROP[k]-ROP['31'] for k in ks])
sp=(x@(y-i))/(x@x); res=y-i-sp*x; print("refit on 12 knots: s'=%.4f rms %.3f"%(sp,np.sqrt((res**2).mean())), dict(zip(ks,np.round(res,2))))
# free coefficient on ideal term too
A=np.c_[i,x]; c,*_=np.linalg.lstsq(A,y,rcond=None); r2=y-A@c; print('two free coefs (a·ideal + b·Rop): a=%.3f b=%.4f rms %.3f'%(c[0],c[1],np.sqrt((r2**2).mean())))
s1=(x@y)/(x@x); r1=y-s1*x; print('rope-only refit: s=%.3f rms %.3f'%(s1,np.sqrt((r1**2).mean())))
