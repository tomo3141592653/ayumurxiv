"""誤差ゼロの基準値: 尾の端の扱い（既定=幾何平均 / skip）と、全個体に一貫した喉÷頭頂の指標を並べる（査読5回目の対応）"""
import os, sys, numpy as np
import unify_window as U
def crown_only(mod, emp, tol=0.20):
    q = mod[:, :, 0]/emp[None, :, 0]; g = q[:, 0]/q[:, 1]
    ok = np.isfinite(g) & (np.abs(q[:, 1]-1) <= tol)
    return g[ok].min() if ok.any() else np.nan
src = os.environ.get('EMP_SOURCE')
for sp in U.SP:
    mod = U.model_table(sp); e = U.EMP[sp]
    g = U.best(mod, e, 0, 0.20)[0]
    print(f'{src} {sp:9s} 尾P={e[2,0]:.0f} 判定指標(TAIL_EDGE={os.environ.get("TAIL_EDGE")}) {g:.3f}  喉÷頭頂のみ {crown_only(mod, e):.3f}  線以下: {g<=1.024} / {crown_only(mod,e)<=1.024}')
