# Chang & Charalampopoulos 1990 (Proc. R. Soc. A 430:577) を原文で照合したあとの再計算（2026-10-20）
# 式(19a)(19b)（λ は μm、0.4–30μm で有効、KK の値との差は平均 5–6%）と、
# 表3の KK の値そのもの（0.40/0.54/0.71μm、炎の高さ 6/8/10mm）を λ の対数で線形補間したものを比べる
import numpy as np, colour
from sumi_check import KS, dilute, lab, m_chang
T3 = {6: [(1.50, .65), (1.63, .48), (1.61, .47)], 8: [(1.60, .66), (1.73, .58), (1.76, .56)],
      10: [(1.64, .67), (1.77, .63), (1.82, .57)]}
LAM = np.log([400, 540, 710])
def m_table(H):
    n = [a for a, b in T3[H]]; k = [b for a, b in T3[H]]
    return lambda l: np.interp(np.log(l), LAM, n) - 1j * np.interp(np.log(l), LAM, k)
const = lambda l: 1.95 - 0.79j
models = [("一定 1.95-0.79i", const), ("式(19)", m_chang)] + [(f"表3 H={H}mm", m_table(H)) for H in (6, 8, 10)]
print("屈折率           媒質  径nm    L*     a*     b*   ΔE00(同じL*の灰)")
for name, f in models:
    for nmed in (1.0, 1.5):
        for d in (30, 80, 200, 400, 600):
            R = dilute(*KS(float(d), f, nmed)); L, A, B = lab(R)
            de = colour.delta_E(np.array([L, A, B]), np.array([L, 0, 0]), method='CIE 2000')
            print(f"{name:15s} {nmed:4.2f} {d:4d}  {L:6.2f} {A:+6.2f} {B:+6.2f}   {de:5.2f}")
