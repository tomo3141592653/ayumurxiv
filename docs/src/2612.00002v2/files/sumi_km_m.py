import numpy as np, miepython, colour
import sys; m = complex(sys.argv[1])
lam = np.arange(400, 701, 10).astype(float)
Rg = 0.85
def KS(d):
    x = np.pi * d / lam
    qe, qs, qb, g = miepython.mie(m, x)
    qa = qe - qs
    K = 2 * qa / d                     # KM の K は吸収の約2倍（拡散光）、体積あたり ∝ Q/d
    S = 0.75 * qs * (1 - g) / d        # 後ろへ散らす分（Mudgett–Richards 風の簡単な換算）
    return K, S
def R_layer(K, S, X):
    S = np.maximum(S, 1e-12)
    a = 1 + K / S; b = np.sqrt(a * a - 1)
    sh, ch = np.sinh(b * S * X), np.cosh(b * S * X)
    return (1 - Rg * (a - b * ch / sh)) / (a - Rg + b * ch / sh)
def lab(R):
    sd = colour.SpectralDistribution(dict(zip(lam, R)))
    XYZ = colour.sd_to_XYZ(sd, illuminant=colour.SDS_ILLUMINANTS['D65']) / 100
    return colour.XYZ_to_Lab(XYZ)
print("d(nm)   L*     a*     b*    （a*>0 赤み, b*<0 青み, b*>0 黄〜茶）")
for d in [20, 40, 80, 120, 160, 200, 300, 400]:
    K, S = KS(d)
    i550 = np.argmin(abs(lam - 550))
    lo, hi = 1e-6, 1e6
    for _ in range(200):               # 550nm で反射率 0.45 になる量 X を二分法で
        X = np.sqrt(lo * hi); r = R_layer(K, S, X)[i550]
        if r > 0.45: lo = X
        else: hi = X
    L, A, B = lab(R_layer(K, S, X))
    print(f"{d:4d}  {L:5.1f}  {A:5.2f}  {B:5.2f}")
