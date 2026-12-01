# 査読への応答: (1) 周りの媒質の屈折率 1.0/1.33/1.5 (2) 屈折率の波長依存（Chang & Charalampopoulos 1990 の煤の式）
# (3) L*、a*、b*、基準の灰色（紙と同じ明るさの無彩色の層）からの ΔE00 も出す
# K, S: K = 2·Cabs/V, S = 0.75·Csca·(1−g)/V（輸送散乱）。紙の反射 0.85、400–700nm 10nm 刻み、D65・2°、白色点 D65
import numpy as np, miepython, colour
nm = np.arange(400, 701, 10).astype(float); Rg = 0.85
D65 = colour.SDS_ILLUMINANTS['D65']
def m_chang(lam_nm):
    L = np.log(lam_nm / 1000)
    n = 1.811 + 0.1263 * L + 0.0270 * L ** 2 + 0.0417 * L ** 3
    k = 0.5821 + 0.1213 * L + 0.2309 * L ** 2 - 0.0100 * L ** 3
    return n - 1j * k
def KS(d, mfun, nmed):
    K = np.zeros_like(nm); S = np.zeros_like(nm)
    for i, l in enumerate(nm):
        mm = mfun(l) / nmed; x = np.pi * d * nmed / l
        qe, qs, qb, g = miepython.mie(mm, x)
        K[i] = 2 * (qe - qs) / d; S[i] = 0.75 * qs * (1 - g) / d
    return K, S
def R_layer(K, S, X):
    S = np.maximum(S, 1e-12); aa = 1 + K / S; b = np.sqrt(aa * aa - 1)
    sh, ch = np.sinh(b * S * X), np.cosh(b * S * X)
    return (1 - Rg * (aa - b * ch / sh)) / (aa - Rg + b * ch / sh)
def lab(R):
    return colour.XYZ_to_Lab(colour.sd_to_XYZ(colour.SpectralDistribution(dict(zip(nm, R))), illuminant=D65) / 100)
def dilute(K, S):
    lo, hi = 1e-9, 1e9
    for _ in range(300):
        X = np.sqrt(lo * hi)
        if R_layer(K, S, X)[15] > 0.45: lo = X
        else: hi = X
    return R_layer(K, S, X)
const = lambda l: 1.95 - 0.79j
if __name__ == "__main__":
    print("屈折率          媒質   径nm    L*     a*     b*   同じL*の灰からのΔE00")
    for mname, mfun in [("一定 1.95-0.79i", const), ("Chang 1990", m_chang)]:
        for nmed in [1.0, 1.33, 1.5]:
            for d in [30, 50, 80, 120, 200, 300, 400]:
                R = dilute(*KS(float(d), mfun, nmed)); L, A, B = lab(R)
                de = colour.delta_E(np.array([L, A, B]), np.array([L, 0, 0]), method='CIE 2000')
                print(f"{mname:14s} {nmed:4.2f}  {d:4d}  {L:6.2f} {A:+6.2f} {B:+6.2f}   {de:5.2f}")
    print("\nChang の式の値:", ", ".join(f"{l:.0f}nm {m_chang(l):.3f}" for l in [400, 550, 700]))
