# 煤に「吸わずに散らすだけの粒」（灰・にかわが痩せてできた隙間など）を混ぜたとき、白い紙の上の淡墨の色はどう動くか
# 煤は直径 ds の詰まった球、散らす粒は直径 dw・相対屈折率 mw。体積比 r（散らす粒 : 煤）
import numpy as np, miepython, colour
nm = np.arange(400, 701, 10).astype(float); Rg = 0.85
D65 = colour.SDS_ILLUMINANTS['D65']
def KS(m, d):
    qe, qs, qb, g = miepython.mie(m, np.pi * d / nm)
    return 2 * (qe - qs) / d, 0.75 * qs * (1 - g) / d          # 体積あたり（∝ Q/d）
def R_layer(K, S, X):
    S = np.maximum(S, 1e-12); aa = 1 + K / S; b = np.sqrt(aa * aa - 1)
    sh, ch = np.sinh(b * S * X), np.cosh(b * S * X)
    return (1 - Rg * (aa - b * ch / sh)) / (aa - Rg + b * ch / sh)
def lab(R):
    return colour.XYZ_to_Lab(colour.sd_to_XYZ(colour.SpectralDistribution(dict(zip(nm, R))), illuminant=D65) / 100)
def dilute(K, S, frac=0.45):
    i = 15; lo, hi = 1e-9, 1e9
    for _ in range(300):
        X = np.sqrt(lo * hi)
        if R_layer(K, S, X)[i] > frac: lo = X
        else: hi = X
    return R_layer(K, S, X)
for ds in [30., 50., 80.]:
    Ks, Ss = KS(1.95 - 0.79j, ds)
    print(f"\n煤 {ds:.0f}nm（混ぜ物なし b* = {lab(dilute(Ks, Ss))[2]:+.2f}）")
    for label, mw in [("空気中の灰・にかわ片 m=1.5", 1.5), ("にかわ中の隙間 m=0.67", 1 / 1.5), ("にかわ中の灰 m=1.05", 1.05)]:
        for dw in [100., 200., 400.]:
            Kw, Sw = KS(mw - 0j, dw)
            row = []
            for r in [0.1, 0.3, 1.0, 3.0]:
                row.append(lab(dilute(Ks + r * Kw, Ss + r * Sw))[2])
            print(f"  {label:22s} {dw:4.0f}nm  r=0.1/0.3/1/3: " + " ".join(f"{v:+6.2f}" for v in row))
