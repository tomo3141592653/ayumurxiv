"""寸法の伸び以外の候補（メラニン屈折率を既知の下限近く、空気の割合 1.0、皮層なし）を同時に限界まで動かしたとき、
喉と頭頂の模型の山（最大の点・主なローブの重心）が実測にどこまで近づくか。"""
import numpy as np, table2_model as m
from residual_map import EMP
from centroid_peak import both
m.n_mel = lambda l: 1.55 + 23700/l**2 - 1j*0.56*np.exp(-l/270)   # n(600nm)≈1.62
for patch in ('gorget', 'crown'):
    for sp in ('branickii', 'hybrid', 'gularis'):
        air, cor, ker, lay, mel, ptt = m.T2[(sp, patch)]
        mx, cg = both(m.stack(air, 0.001, ker, lay, mel, ptt, fa=1.0, fa_top=1.0))
        print(f'{sp:9s} {patch:6s} 実測 {EMP[(sp,patch)]}  併用の模型 最大 {mx:.0f}（差 {mx-EMP[(sp,patch)]:+.0f}）  重心 {cg:.0f}（差 {cg-EMP[(sp,patch)]:+.0f}）')
