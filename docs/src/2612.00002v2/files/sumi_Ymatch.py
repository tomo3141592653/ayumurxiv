"""査読（12/1、論文の原稿）への応答(1): 濃さを 550nm の反射ではなく明るさ Y（D65）でそろえても、b* と ΔE00 の主な値は保たれるか。

模型は sumi_km.py と同じ（球の Mie、空気、紙 0.85、KM、D65・2°）。
目標の Y は、550nm でそろえたときの 30nm の層の Y（L*≈73）。濃さの比較（sumi_sweep.py）に対応させて、
その他に 550nm で紙の 0.80 / 0.30 倍に当たる Y でも出す。
実行: uv run --no-project --with miepython==2.5.5 --with colour-science==0.4.6 --with numpy python sumi_Ymatch.py
"""
import numpy as np, miepython, colour

lam = np.arange(400, 701, 10).astype(float)
Rg = 0.85
i550 = int(np.argmin(abs(lam - 550)))
D65 = colour.SDS_ILLUMINANTS["D65"]


def KS(m, d):
    qe, qs, qb, g = miepython.mie(m, np.pi * d / lam)
    return 2 * (qe - qs) / d, 0.75 * qs * (1 - g) / d


def R_layer(K, S, X):
    S = np.maximum(S, 1e-12)
    a = 1 + K / S; b = np.sqrt(a * a - 1)
    t = np.tanh(np.minimum(b * S * X, 50))
    return (1 - Rg * (a - b / t)) / (a - Rg + b / t)


def XYZ(R):
    return colour.sd_to_XYZ(colour.SpectralDistribution(dict(zip(lam, R))), illuminant=D65) / 100


def solve(K, S, f):
    lo, hi = 1e-8, 1e8
    for _ in range(200):
        X = np.sqrt(lo * hi)
        lo, hi = (X, hi) if f(R_layer(K, S, X)) else (lo, X)
    return R_layer(K, S, X)


def lab_de(R):
    L, a, b = colour.XYZ_to_Lab(XYZ(R))
    de = colour.delta_E(np.array([L, a, b]), np.array([L, 0.0, 0.0]), method="CIE 2000")
    return L, b, de


DS = [30, 50, 80, 200, 300, 400, 600, 1000]
MS = {"1.95-0.79i": 1.95 - 0.79j, "1.75-0.63i": 1.75 - 0.63j, "1.95-0.96i": 1.95 - 0.96j}
for frac in (0.53, 0.80, 0.30):
    K30, S30 = KS(1.95 - 0.79j, 30)
    Yt = XYZ(solve(K30, S30, lambda R: R[i550] > frac * Rg))[1]
    print(f"\n=== 550nm で紙の {frac} 倍 と、それに当たる Y = {Yt:.4f}（30nm・1.95-0.79i の Y）でそろえた比較")
    print("屈折率       径nm   550nmでそろえる: L*  b*  ΔE00    Yでそろえる: L*  b*  ΔE00")
    for name, m in MS.items():
        if frac != 0.53 and name != "1.95-0.79i":
            continue
        for d in DS:
            K, S = KS(m, d)
            A = lab_de(solve(K, S, lambda R: R[i550] > frac * Rg))
            B = lab_de(solve(K, S, lambda R: XYZ(R)[1] > Yt))
            print(f"{name:11s} {d:5d}      {A[0]:6.2f} {A[1]:+6.2f} {A[2]:5.2f}        {B[0]:6.2f} {B[1]:+6.2f} {B[2]:5.2f}")
    # 符号が負に変わる径（1.95-0.79i、細かく）
    for name, m in MS.items():
        if frac != 0.53:
            break
        prev = None
        for d in np.geomspace(100, 1000, 200):
            K, S = KS(m, d)
            b = lab_de(solve(K, S, lambda R: XYZ(R)[1] > Yt))[1]
            if prev is not None and prev > 0 >= b:
                print(f"  {name}: Y でそろえると b* が最初に負になる径 ≈ {d:.0f} nm")
                break
            prev = b
