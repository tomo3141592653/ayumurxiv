"""型I・II で雑種・gularis の指標が線を割る設定で、各部位のスペクトルの極大を全部出す。窓で選んだ山が実測に対応する山かを確かめる。"""
import numpy as np
import table2_model as m
from residual_map import EMP
import joint_search_types as T
from scipy.signal import find_peaks
n600 = T.n600
CASES = [('I', 'hybrid', 1.75, 0.0, 0.0), ('II', 'hybrid', 1.75, 0.0, 0.0), ('II', 'gularis', 1.55, 0.0, 0.0)]
for t, sp, n, cs, pt in CASES:
    print(f'--- 型{t} {sp} n600={n} 皮層×{cs} 上の板 {pt}')
    for p in ('gorget', 'crown', 'tail'):
        air, cor, ker, lay, mel, ptt = m.T2[(sp, p)]; D = 2*mel + air
        R = T.refl(T.stack(air, cs*cor, ker, lay, mel, D + pt*(ptt - D)), T.TYPES[t], n - n600)
        pk, _ = find_peaks(R, prominence=0.005)
        c, ok = T.lobe(R, hi=T.HI.get(p, 800))
        print(f'  {p:6s} 実測 {EMP[(sp,p)]:.0f}  選んだ重心 {c:.0f}  極大(nm:高さ) ' + ' '.join(f'{T.lams[i]:.0f}:{R[i]:.3f}' for i in pk))
