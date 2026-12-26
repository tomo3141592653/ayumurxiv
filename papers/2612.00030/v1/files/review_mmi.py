"""査読: 相互作用のある膜の MMI。
S=-log Z。MMI の余裕 I=log[Z_A Z_B Z_C Z_ABC/(Z_AB Z_BC Z_AC Z_0)]。
(1) 1セル r^2=x^2+y^2+z^2 (n 成分)、w=exp(-b sqrt(1+r^2))。動径積分とベッセル関数の式。
(2) 辺ごとの重みだけ。K4 (0,a,b,c)、kappa は2値の独立な混合。64項の厳密な和で最小化。"""
import numpy as np, itertools
from scipy.special import kve,gammaln
from scipy.integrate import quad
from scipy.optimize import minimize
print('(1)')
for n in (1,2,3):
  for b in (1e-3,.1,1,3,10,30):
    L=[]; L2=[]
    for k in range(4):
        d=k*n; nu=(d+1)/2
        L.append(np.log(2)+(d-1)/2*np.log(2*np.pi/b)+np.log(kve(nu,b)))
        if d==0: L2.append(0.)
        else:
            f=lambda r:r**(d-1)*np.exp(-b*(np.sqrt(1+r*r)-1))
            q=sum(quad(f,a/b if b<1 else a/np.sqrt(b),c/b if b<1 else c/np.sqrt(b),epsabs=0,epsrel=1e-11)[0] for a,c in ((0,2),(2,10),(10,40),(40,200)))
            L2.append(np.log(q)+np.log(2)+d/2*np.log(np.pi)-gammaln(d/2))
    t=lambda L:L[3]-3*L[2]+3*L[1]-L[0]
    print(f'n={n} b={b}: MMI の余裕 {t(L):+.6f} 直接積分 {t(L2):+.6f}')
print('(2)')
E=[(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)]
P=[]
for i,j in E:
    v=np.zeros(4); v[i]+=1; v[j]-=1; P.append(np.outer(v,v)[1:,1:])
P=np.array(P); C=np.array(list(itertools.product((0,1),repeat=6)))
subs={'A':[0],'B':[1],'C':[2],'AB':[0,1],'AC':[0,2],'BC':[1,2],'ABC':[0,1,2]}
def I(th,n=1,full=False):
    k0=np.exp(np.clip(th[:6],-14,14)); k1=np.exp(np.clip(th[6:12],-14,14)); p=1/(1+np.exp(-np.clip(th[12:],-14,14)))
    K=np.where(C==0,k0,k1); pr=np.where(C==0,p,1-p).prod(1)
    M=np.einsum('ke,eij->kij',K,P); L={}
    for s,ix in subs.items():
        d=np.linalg.det(M[:,ix][:,:,ix]); L[s]=np.log((pr*np.abs(d)**(-n/2)).sum())
    r=L['A']+L['B']+L['C']+L['ABC']-L['AB']-L['AC']-L['BC']
    ssa=[L['ABC']+L[x]-L[y]-L[z] for x,y,z in (('A','AB','AC'),('B','AB','BC'),('C','AC','BC'))]
    return (r,min(ssa)) if full else r
rng=np.random.default_rng(0); best=(9,None); neg=0
for t in range(3000):
    th=rng.normal(size=18)*3; v=I(th); neg+=v<-1e-9
    if v<best[0]: best=(v,th)
print('無作為 3000 組で負の数',neg,'最小',best[0])
for t in range(6):
    r=minimize(I,best[1]+rng.normal(size=18)*(t>0)*.7,method='Nelder-Mead',options=dict(maxiter=2500,maxfev=2500))
    if r.fun<best[0]: best=(r.fun,r.x)
th=best[1]; print('最小化後 (MMI の余裕, SSA の余裕の最小)',I(th,full=True)); print(' k0',np.exp(th[:6]),'\n k1',np.exp(th[6:12]),'\n p',1/(1+np.exp(-th[12:])))
