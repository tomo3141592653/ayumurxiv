# 粒の大きさに幅があるとき（個数で対数正規分布）、白い紙の上の淡墨の色
# 「一次粒子の平均が50nm」でも、体積は大きい粒が持つので色は大きい粒で決まるか
import numpy as np, miepython, colour
nm = np.arange(400, 701, 10).astype(float); Rg = 0.85; m = 1.95 - 0.79j
D65 = colour.SDS_ILLUMINANTS['D65']
ds = np.exp(np.linspace(np.log(5), np.log(2000), 300))
Cabs = []; Csca = []
for d in ds:
    qe, qs, qb, g = miepython.mie(m, np.pi * d / nm)
    A = np.pi * d * d / 4
    Cabs.append((qe - qs) * A); Csca.append(qs * (1 - g) * A)
Cabs = np.array(Cabs); Csca = np.array(Csca); V = np.pi * ds ** 3 / 6
def R_layer(K, S, X):
    S = np.maximum(S, 1e-12); aa = 1 + K / S; b = np.sqrt(aa * aa - 1)
    sh, ch = np.sinh(b * S * X), np.cosh(b * S * X)
    return (1 - Rg * (aa - b * ch / sh)) / (aa - Rg + b * ch / sh)
def color(dg, sg):
    w = np.exp(-0.5 * (np.log(ds / dg) / np.log(sg)) ** 2)        # 個数の重み（対数刻みなので dlnD で一様）
    K = 2 * (w[:, None] * Cabs).sum(0) / (w * V).sum(); S = 0.75 * (w[:, None] * Csca).sum(0) / (w * V).sum()
    lo, hi = 1e-9, 1e9
    for _ in range(300):
        X = np.sqrt(lo * hi)
        if R_layer(K, S, X)[15] > 0.45: lo = X
        else: hi = X
    R = R_layer(K, S, X)
    Lab = colour.XYZ_to_Lab(colour.sd_to_XYZ(colour.SpectralDistribution(dict(zip(nm, R))), illuminant=D65) / 100)
    dv = np.exp((w * V * np.log(ds)).sum() / (w * V).sum())      # 体積で重みをつけた幾何平均径
    return Lab[2], dv
print("個数の中央値  幅σg   体積で見た中央  b*")
for dg in [30, 50, 80]:
    for sg in [1.3, 1.6, 2.0, 2.5]:
        b, dv = color(dg, sg)
        print(f"  {dg:4d}nm     {sg:.1f}    {dv:7.0f}nm   {b:+6.2f}")
