"""補正なしの模型の山と実測の山を、種×部位で並べる（尾が比に効く理由を見る）"""
import os, numpy as np
import unify_window as U
m=U.m if hasattr(U,'m') else None
for sp in U.SP:
    base=[]
    for pi in range(3):
        L=U.m.stack(*U.m.T2[(sp, U.P[pi])])
        base.append(U.defs(U.R_of([(U.nk if kd=='k' else (U.nm0 if kd=='m' else f+(1-f)*U.nm0), th) for kd,th,f in L]), pi)[0])
    e=U.EMP[sp][:,0]
    print(f'{os.environ.get("EMP_SOURCE")} {sp:9s} 喉/頭頂/尾 模型 {"/".join(f"{x:.0f}" for x in base)}  実測 {"/".join(f"{x:.0f}" for x in e)}  模型÷実測 {"/".join(f"{b/x:.3f}" for b,x in zip(base,e))}')
