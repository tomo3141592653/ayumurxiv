# 査読（2026-10-20）: 測色の波長範囲の打ち切り。400–700nm と 380–780nm（10nm 刻み）で b* と ΔE00 を比べる
# 詰まった球、屈折率は一定 1.95−0.79i（範囲外も同じと仮定）と、Chang 1990 の式(19)（0.4μm 未満は式の範囲外の外挿）
import numpy as np, miepython, colour
from sumi_check import m_chang
Rg = 0.85; D65 = colour.SDS_ILLUMINANTS['D65']
def run(nm, d, mf):
    K = np.zeros_like(nm); S = np.zeros_like(nm)
    for i, l in enumerate(nm):
        qe, qs, qb, g = miepython.mie(mf(l), np.pi * d / l)
        K[i] = 2 * (qe - qs) / d; S[i] = 0.75 * qs * (1 - g) / d
    i550 = int(np.argmin(abs(nm - 550)))
    def R(X):
        Ss = np.maximum(S, 1e-12); a = 1 + K / Ss; b = np.sqrt(a * a - 1)
        sh, ch = np.sinh(b * Ss * X), np.cosh(b * Ss * X)
        return (1 - Rg * (a - b * ch / sh)) / (a - Rg + b * ch / sh)
    lo, hi = 1e-6, 1e6
    for _ in range(200):
        X = np.sqrt(lo * hi)
        if R(X)[i550] > 0.45: lo = X
        else: hi = X
    sd = colour.SpectralDistribution(dict(zip(nm, R(X))))
    L, A, B = colour.XYZ_to_Lab(colour.sd_to_XYZ(sd, illuminant=D65) / 100)
    return L, A, B, colour.delta_E(np.array([L, A, B]), np.array([L, 0, 0]), method='CIE 2000')
const = lambda l: 1.95 - 0.79j
print("屈折率      径nm   400–700: b*  ΔE00   380–780: b*  ΔE00")
for name, mf in (("一定", const), ("Chang式", m_chang)):
    for d in (30, 80, 200, 300, 400, 600):
        a = run(np.arange(400, 701, 10.), d, mf); b = run(np.arange(380, 781, 10.), d, mf)
        print(f"{name:8s} {d:5d}   {a[2]:+6.2f} {a[3]:5.2f}      {b[2]:+6.2f} {b[3]:5.2f}")
