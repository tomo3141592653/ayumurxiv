# RDG-FA（Sorensen 2001 の形）で、直径 dp の一次粒子 N 個の疎な凝集体
import numpy as np, colour
m = 1.95 + 0.79j
lam = np.arange(400, 701, 10).astype(float) * 1e-9
Rg = 0.85; dp = 30e-9; a = dp / 2; Df = 1.8; kf = 1.3
mm = m * m; E = ((mm - 1) / (mm + 2)).imag; F = abs((mm - 1) / (mm + 2)) ** 2
def KS(N):
    k = 2 * np.pi / lam
    Cabs1 = 4 * np.pi * k * a ** 3 * E                     # 一次粒子の吸収断面積
    Csca1 = 8 / 3 * np.pi * k ** 4 * a ** 6 * F
    Rgyr = a * (N / kf) ** (1 / Df)
    q2 = (k * Rgyr) ** 2
    # 全散乱の形の因子（Sorensen の近似: 小さい q で 1−(2/3)q²、大きい q で ∝ q^-Df）
    G = (1 + 4 * q2 / (3 * Df)) ** (-Df / 2)
    Cabs = N * Cabs1; Csca = N * N * Csca1 * G
    gfac = 1 - G                                           # 前方へ散らす度合いの粗い目安
    V = N * 4 / 3 * np.pi * a ** 3
    return 2 * Cabs / V, 0.75 * Csca * (1 - gfac) / V
def R_layer(K, S, X):
    S = np.maximum(S, 1e-12); aa = 1 + K / S; b = np.sqrt(aa * aa - 1)
    sh, ch = np.sinh(b * S * X), np.cosh(b * S * X)
    return (1 - Rg * (aa - b * ch / sh)) / (aa - Rg + b * ch / sh)
nm = np.arange(400, 701, 10).astype(float)
print("N     回転半径(nm)   L*     a*     b*")
for N in [1, 10, 100, 1000, 10000]:
    K, S = KS(N); i = 15
    lo, hi = 1e-12, 1e3
    for _ in range(200):
        X = np.sqrt(lo * hi); r = R_layer(K, S, X)[i]
        if r > 0.45: lo = X
        else: hi = X
    sd = colour.SpectralDistribution(dict(zip(nm, R_layer(K, S, X))))
    L, A, B = colour.XYZ_to_Lab(colour.sd_to_XYZ(sd, illuminant=colour.SDS_ILLUMINANTS['D65']) / 100)
    print(f"{N:5d}  {a*(N/kf)**(1/Df)*1e9:8.0f}      {L:5.1f}  {A:5.2f}  {B:5.2f}")
