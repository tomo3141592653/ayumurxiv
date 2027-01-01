import numpy as np
IDm={'31':4.84,'41':6.36,'51':7.41,'52':6.83,'61':7.93,'62':7.87,'63':8.37,'71':9.88,'72':9.10,'73':9.25,'74':9.74,'75':8.82,'76':8.64,'77':9.45}
ROP={'31':32.7436,'41':42.0887,'51':47.2016,'52':49.4701,'61':56.7058,'62':57.0235,'63':57.8392,'71':61.4067,'72':63.8556,'73':63.9285,'74':64.2687,'75':65.2560,'76':65.6924,'77':65.6086}
CN={'41':22.9,'51':248,'52':156,'61':1770,'62':2050,'63':4140}
Y7={'71':10.380,'72':9.748,'73':10.035,'74':10.821,'75':9.892,'76':9.829,'77':10.826}
def fit(ks,D):
    y=np.log([D[k] for k in ks]); i=np.array([IDm[k]-IDm['31'] for k in ks]); x=np.array([ROP[k]-ROP['31'] for k in ks]); return (x@(y-i))/(x@x)
def rms7(s): r=[Y7[k]-(IDm[k]-IDm['31']+s*(ROP[k]-ROP['31'])) for k in Y7]; return np.sqrt(np.mean(np.square(r))), np.mean(r)
ks=list(CN); s0=fit(ks,CN); print("all6 s'=%.4f  7x rms %.3f mean %.3f"%(s0,*rms7(s0)))
for k in ks:
    s=fit([q for q in ks if q!=k],CN); print(' drop',k,"s'=%.4f  7x rms %.3f mean %+.3f"%(s,*rms7(s)))
# best s' for 7-crossing alone
x=np.array([ROP[k]-ROP['31'] for k in Y7]); y=np.array([Y7[k]-(IDm[k]-IDm['31']) for k in Y7]); s7=(x@y)/(x@x); print("7x-only s'=%.4f rms %.3f"%(s7,rms7(s7)[0]))
