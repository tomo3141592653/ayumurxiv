"""個体×部位ごとに、実測の山に合わせるのに要る倍率を二分法で求める。
(a) 層の法線方向の長さ全部を s 倍（斜めの切片）
(b) 空気孔の径だけを s 倍（樹脂の変形で空気が膨らんだ）
メラニン屈折率は Stavenga 2015 のまま。実測の山は residual_map.EMP（目読み）。
"""
import numpy as np, table2_model as m
from residual_map import EMP, lams
m.n_mel = lambda l: 1.648 + 23700/l**2 - 1j*0.56*np.exp(-l/270)
def pk(v): return lams[np.argmax(m.refl(lams, m.stack(*v, fa=0.8)))]
def solve(f, target, lo=0.3, hi=1.3):
    for _ in range(18):
        mid = (lo+hi)/2
        if f(mid) > target: hi = mid
        else: lo = mid
    return (lo+hi)/2
if __name__ == '__main__':
    print(f'{"":20s} {"全部":>6s} {"空気だけ":>8s}')
    for patch in ('gorget','crown','tail'):
        for sp in ('branickii','hybrid','gularis'):
            air, cortex, ker, layers, mel, pttop = m.T2[(sp,patch)]
            t = EMP[(sp,patch)]
            sa = solve(lambda s: pk((air*s, cortex*s, ker*s, layers, mel*s, pttop*s)), t)
            sb = solve(lambda s: pk((air*s, cortex, ker, layers, mel, pttop)), t, lo=0.0, hi=1.5)
            print(f'{sp:9s} {patch:7s} 実測{t:4d}  {sa:6.2f} {sb:8.2f}   (空気 {air}nm → {air*sb:.0f}nm)')
