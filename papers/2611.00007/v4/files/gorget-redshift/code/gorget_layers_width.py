"""喉の模型の層数を変えて、山の位置と半値全幅の割合（幅÷山）を実測（約0.16）と比べる"""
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
    air,cortex,ker,layers,mel,pttop=U.m.T2[(sp,'gorget')]
    out=[]
    for nl in (int(layers),int(layers)+3,int(layers)+6,int(layers)+10):
        L=U.m.stack(air,cortex,ker,nl,mel,pttop)
        R=U.R_of([(U.nk if kd=='k' else (U.nm0 if kd=='m' else f+(1-f)*U.nm0), th) for kd,th,f in L])
        p,w=fw(U.lams[m],R[m]); out.append(f'層{nl}: 山{p:.0f} 幅{w:.0f} 割合{w/p:.2f}')
    print(sp,' | '.join(out))
