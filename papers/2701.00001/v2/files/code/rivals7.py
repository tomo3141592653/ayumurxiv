import numpy as np, itertools
IDm={'31':4.84,'41':6.36,'51':7.41,'52':6.83,'61':7.93,'62':7.87,'63':8.37,'71':9.88,'72':9.10,'73':9.25,'74':9.74,'75':8.82,'76':8.64,'77':9.45}
ROP={'31':32.7436,'41':42.0887,'51':47.2016,'52':49.4701,'61':56.7058,'62':57.0235,'63':57.8392,'71':61.4067,'72':63.8556,'73':63.9285,'74':64.2687,'75':65.2560,'76':65.6924,'77':65.6086}
CR={k:int(k[0]) for k in IDm}
CN={'41':22.9,'51':248,'52':156,'61':1770,'62':2050,'63':4140}
Y={**{k:np.log(v) for k,v in CN.items()},'71':10.380,'72':9.748,'73':10.035,'74':10.821,'75':9.892,'76':9.829,'77':10.826}
tr=list(CN); te=['71','72','73','74','75','76','77']
I=lambda ks:np.array([IDm[k]-IDm['31'] for k in ks]); R=lambda ks:np.array([ROP[k]-ROP['31'] for k in ks]); C=lambda ks:np.array([CR[k]-3 for k in ks],float)
y=lambda ks:np.array([Y[k] for k in ks])
models={
 'rope only  s·ΔR':        lambda ks:[R(ks)],
 'ideal only α·I':         lambda ks:[I(ks)],
 'ideal+ΔR (a=1 fixed)':   None,
 'a·I + s·ΔR':             lambda ks:[I(ks),R(ks)],
 'I + c·Δcross (a=1)':     'cr',
 'a·I + c·Δcross':         lambda ks:[I(ks),C(ks)],
 'c·Δcross only':          lambda ks:[C(ks)],
 'a·I + s·ΔR + c0 (intercept)': lambda ks:[I(ks),R(ks),np.ones(len(ks))],
}
print('%-30s %6s  train-rms  test-rms  test-mean   (7x within, 7_1 base) rms'%('model','params'))
for name,f in models.items():
    if f is None:
        Xtr=[R(tr)]; ytr=y(tr)-I(tr); Xte=[R(te)]; yte=y(te)-I(te)
    elif f=='cr':
        Xtr=[C(tr)]; ytr=y(tr)-I(tr); Xte=[C(te)]; yte=y(te)-I(te)
    else:
        Xtr=f(tr); ytr=y(tr); Xte=f(te); yte=y(te)
    A=np.c_[tuple(Xtr)]; c,*_=np.linalg.lstsq(A,ytr,rcond=None)
    rtr=ytr-A@c; B=np.c_[tuple(Xte)]; rte=yte-B@c
    w=rte-rte[0]   # within 7-crossing relative to 7_1
    print('%-30s %6d  %8.3f  %8.3f  %+8.3f   %.3f   coef %s'%(name,len(c),np.sqrt(np.mean(rtr**2)),np.sqrt(np.mean(rte**2)),rte.mean(),np.sqrt(np.mean(w[1:]**2)),np.round(c,3)))
# within-7 only: does ΔRop reduce residual of ideal-only?
yy=np.array([Y[k]-Y['71'] for k in te[1:]]); ii=np.array([IDm[k]-IDm['71'] for k in te[1:]]); rr=np.array([ROP[k]-ROP['71'] for k in te[1:]])
print('\nwithin 7-crossing (6 diffs vs 7_1): ideal-only rms %.3f; ideal+0.1876ΔR rms %.3f; best s within: %.3f'%(np.sqrt(np.mean((yy-ii)**2)),np.sqrt(np.mean((yy-ii-0.1876*rr)**2)),(rr@(yy-ii))/(rr@rr)))
print('corr(ideal, rope) on 13 knots: %.3f ; within 7x: %.3f'%(np.corrcoef(I(tr+te),R(tr+te))[0,1],np.corrcoef(ii,rr)[0,1]))
