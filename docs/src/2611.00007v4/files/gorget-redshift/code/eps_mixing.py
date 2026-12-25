"""空気の層の実効屈折率を、屈折率の線形混合 n=fa+(1-fa)n_mel でなく、誘電率の混合 n=sqrt(fa+(1-fa)n_mel^2) で作り、測った fa≈0.52 で山の位置と幅の割合を見る"""
import numpy as np
import unify_window as U
def fw(x,y):
    i=int(np.argmax(y)); h=y[i]/2; l=i
    while l>0 and y[l]>h: l-=1
    r=i
    while r<len(y)-1 and y[r]>h: r+=1
    return x[i], x[r]-x[l]
m=(U.lams>=400)&(U.lams<=1000)
for sp in U.SP:
    air,cortex,ker,layers,mel,pttop=U.m.T2[(sp,'gorget')]; out=[]
    for mode in ('線形0.8','誘電率0.8','誘電率0.52','線形0.52'):
        import re; fa=float(re.search(r'[0-9.]+$',mode).group())
        L=U.m.stack(air,cortex,ker,int(layers),mel,pttop,fa=fa,fa_top=fa)
        if mode.startswith('線形'): nn=lambda f: f+(1-f)*U.nm0
        else: nn=lambda f: np.sqrt(f+(1-f)*U.nm0**2)
        R=U.R_of([(U.nk if kd=='k' else (U.nm0 if kd=='m' else nn(f)), th) for kd,th,f in L])
        p,w=fw(U.lams[m],R[m]); out.append(f'{mode}: 山{p:.0f} 割合{w/p:.2f}')
    print(sp,' | '.join(out))
