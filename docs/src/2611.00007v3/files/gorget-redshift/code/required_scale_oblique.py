"""斜めの切片の模型: 球の空気孔は断面が円で伸びないので air はそのまま、層状の寸法（mel, ker, cortex, pttop）だけ s 倍。
個体×部位ごとに実測の山に合う s を求め、cosφ = s として切片の傾き φ を出す。"""
import numpy as np, table2_model as m
from required_scale import solve, pk, EMP
for patch in ('gorget','crown','tail'):
    for sp in ('branickii','hybrid','gularis'):
        air, cortex, ker, layers, mel, pttop = m.T2[(sp,patch)]
        t = EMP[(sp,patch)]
        s = solve(lambda s: pk((air, cortex*s, ker*s, layers, mel*s, pttop*s)), t, lo=0.0, hi=1.5)
        phi = np.degrees(np.arccos(min(s,1))) if s <= 1 else float('nan')
        print(f'{sp:9s} {patch:7s} 実測{t:4d}  層状の寸法の倍率 {s:5.2f}  傾き φ={phi:4.0f}°')
