# 査読への応答2: 淡墨の濃さ（550nm の反射 0.30〜0.80）と、紙の色の傾き（青寄り〜黄寄り）を振って、
# 青い側の最小 b* と、紙そのものの色からの ΔE00 がどう動くか。屈折率一定 1.95−0.79i、空気中
import numpy as np, miepython, colour
nm = np.arange(400, 701, 10).astype(float)
D65 = colour.SDS_ILLUMINANTS['D65']
def KS(d):
    qe, qs, qb, g = miepython.mie(1.95 - 0.79j, np.pi * d / nm)
    return 2 * (qe - qs) / d, 0.75 * qs * (1 - g) / d
def R_layer(K, S, X, Rg):
    S = np.maximum(S, 1e-12); aa = 1 + K / S; b = np.sqrt(aa * aa - 1)
    sh, ch = np.sinh(b * S * X), np.cosh(b * S * X)
    return (1 - Rg * (aa - b * ch / sh)) / (aa - Rg + b * ch / sh)
def lab(R):
    return colour.XYZ_to_Lab(colour.sd_to_XYZ(colour.SpectralDistribution(dict(zip(nm, R))), illuminant=D65) / 100)
def at(K, S, Rg, target):
    lo, hi = 1e-9, 1e9
    for _ in range(300):
        X = np.sqrt(lo * hi)
        if R_layer(K, S, X, Rg)[15] > target: lo = X
        else: hi = X
    return R_layer(K, S, X, Rg)
sizes = [30, 80, 200, 300, 400, 600, 1000]
ks = {d: KS(float(d)) for d in sizes}
def paper(t):   # t>0 で青側が暗い黄みの紙、t<0 で赤側が暗い青みの紙。550nm で 0.85
    return 0.85 * (1 + t * (nm - 550) / 300)
print("紙の傾き 紙b*   R550   " + "  ".join(f"{d:>5d}nm" for d in sizes) + "   （各粒径の b*、括弧なし）")
for t in [-0.15, 0.0, 0.15, 0.3]:
    Rg = paper(t); pb = lab(Rg)
    for target in [0.30, 0.45, 0.60, 0.80]:
        tr = target * 0.85
        row = [lab(at(*ks[d], Rg, tr)) for d in sizes]
        print(f" {t:+.2f}  {pb[2]:+6.2f}   {target:.2f}  " + "  ".join(f"{r[2]:+7.2f}" for r in row))
print("\n無彩色の紙で、紙と同じ色合いの灰（a*=b*=0）からの ΔE00")
Rg = paper(0.0)
for target in [0.30, 0.45, 0.60, 0.80]:
    row = []
    for d in sizes:
        L, A, B = lab(at(*ks[d], Rg, target * 0.85))
        row.append(colour.delta_E(np.array([L, A, B]), np.array([L, 0, 0]), method='CIE 2000'))
    print(f"  R550/紙={target:.2f}  " + "  ".join(f"{v:7.2f}" for v in row))
