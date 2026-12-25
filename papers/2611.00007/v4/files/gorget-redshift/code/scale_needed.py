"""部位ごとに、測った fa（図S1 の平均: 喉0.52・頭頂0.52・尾0.38、線形混合）を入れ、山の位置が実測に合う寸法の一律倍率 s を探す。喉の s が頭頂より小さければ、寸法が部位で違う（斜めの切片が喉で強い等）候補になる。"""
import numpy as np
import unify_window as U, dryad_emp as D
FA={'gorget':0.52,'crown':0.52,'tail':0.38}
mm=(U.lams>=400)&(U.lams<=900)
def peak(sp,p,s,fa):
    air,cortex,ker,layers,mel,pttop=U.m.T2[(sp,p)]
    L=U.m.stack(air*s,cortex*s,ker*s,int(layers),mel*s,pttop*s,fa=fa,fa_top=fa)
    R=U.R_of([(U.nk if kd=='k' else (U.nm0 if kd=='m' else f+(1-f)*U.nm0), th) for kd,th,f in L])
    x=U.lams[mm]; y=R[mm]; return x[int(np.argmax(y))]
S=np.arange(0.5,1.31,0.01)
for sp in U.SP:
    out=[]
    for p in ('gorget','crown','tail'):
        y=np.mean([v for k,v in D.SPEC.items() if k[0]==sp and k[1]==p],axis=0)
        e=(D.wl>=420)&(D.wl<=700); pe=D.wl[e][int(np.argmax(y[e]))]
        best=min(S,key=lambda s:abs(peak(sp,p,s,FA[p])-pe)); out.append(f'{p}: 実測山{pe:.0f} s={best:.2f}')
    print(sp,' | '.join(out))
