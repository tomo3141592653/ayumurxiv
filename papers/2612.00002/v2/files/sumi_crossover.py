"""淡い（tint）から真っ黒（masstone）まで、層の量を動かすと、細かい煤と粗い煤のどちらが青いかが入れ替わるか。

模型は sumi_km.py と同じ（煤の球の Mie、2定数 Kubelka–Munk、白い紙 Rg=0.85、D65・2°、CIELAB）。
足したもの:
  - 煤のまわりの媒質（空気 1.0 か にかわ・塗料の樹脂 1.5）。Mie は相対屈折率と媒質の中の波長で解く
  - 層の量 X を、550nm の反射が紙の 0.9 倍から、紙が見えない極限（R∞）の近くまで動かす
  - 塗膜の表面の照り返し（Saunderson の補正）。媒質 1.5 のときだけ、鏡面を除いた測り方（SCE）で
    R = (1-k1)(1-k2) Rb / (1 - k2 Rb)、k1 = 0.04、k2 = 0.6
実行: uv run --no-project --with miepython==2.5.5 --with colour-science==0.4.6 --with numpy python sumi_crossover.py
"""
import numpy as np, miepython, colour

lam = np.arange(400, 701, 10).astype(float)
Rg = 0.85
i550 = int(np.argmin(abs(lam - 550)))
M_SOOT = 1.95 - 0.79j
DS = [20, 30, 50, 80, 120, 200, 300, 400, 600]


def KS(d, n_med):
    x = np.pi * d * n_med / lam
    qe, qs, qb, g = miepython.mie(M_SOOT / n_med, x)
    return 2 * (qe - qs) / d, 0.75 * qs * (1 - g) / d


def R_layer(K, S, X):
    S = np.maximum(S, 1e-12)
    a = 1 + K / S; b = np.sqrt(a * a - 1)
    t = np.tanh(np.minimum(b * S * X, 50))
    # sinh/cosh の比を tanh で書き直し、厚い層でもあふれないようにした（sumi_km.py と同じ式）
    return (1 - Rg * (a - b / t)) / (a - Rg + b / t)


def R_inf(K, S):
    q = K / np.maximum(S, 1e-12)
    return 1 + q - np.sqrt(q * q + 2 * q)


def saunderson(Rb, k1=0.04, k2=0.6):
    return (1 - k1) * (1 - k2) * Rb / (1 - k2 * Rb)


def lab(R):
    sd = colour.SpectralDistribution(dict(zip(lam, R)))
    return colour.XYZ_to_Lab(colour.sd_to_XYZ(sd, illuminant=colour.SDS_ILLUMINANTS["D65"]) / 100)


def X_for(K, S, target):
    lo, hi = 1e-8, 1e8
    for _ in range(300):
        X = np.sqrt(lo * hi)
        if R_layer(K, S, X)[i550] > target:
            lo = X
        else:
            hi = X
    return X


def run(n_med, sat):
    tag = f"媒質 {n_med}" + ("・表面の照り返しを補正（SCE）" if sat else "・表面の照り返しなし")
    print(f"\n=== {tag}")
    ks = {d: KS(d, n_med) for d in DS}
    # 面積あたりの煤の体積 X を、30nm の粒で淡墨の濃さ（550nm で紙の 0.53 倍）になる量 X0 を単位に動かす
    X0 = X_for(*ks[30], 0.53 * Rg)
    print("各粒径の b*（列）を、面積あたりの煤の量 X/X0（行）ごとに。X0 は 30nm の粒で 550nm の反射が紙の 0.53 倍になる量。括弧は L*")
    print("X/X0    " + "".join(f"{d:>13d}" for d in DS) + "   最も青い粒径 / 最も茶い粒径")
    for f in [0.25, 1, 4, 16, 64, 256, 1024]:
        cells, bs = [], []
        for d in DS:
            R = R_layer(*ks[d], f * X0)
            if sat:
                R = saunderson(R)
            L, a, b = lab(R)
            cells.append(f"{b:+6.2f}({L:4.1f})"); bs.append(b)
        print(f"{f:<7}" + "".join(f"{c:>13}" for c in cells) + f"   {DS[int(np.argmin(bs))]}nm / {DS[int(np.argmax(bs))]}nm")
    bs = []
    cells = []
    for d in DS:
        R = R_inf(*ks[d])
        if sat:
            R = saunderson(R)
        L, a, b = lab(R)
        cells.append(f"{b:+6.2f}({L:4.1f})"); bs.append(b)
    print("R∞     " + "".join(f"{c:>13}" for c in cells) + f"   {DS[int(np.argmin(bs))]}nm / {DS[int(np.argmax(bs))]}nm")
    # 30nm と 400nm の b* の差の符号が変わる量を二分法で
    def diff(f):
        out = []
        for d in (30, 400):
            R = R_layer(*ks[d], f * X0)
            if sat:
                R = saunderson(R)
            out.append(lab(R)[2])
        return out[0] - out[1]
    lo, hi = 1.0, 1024.0
    if diff(lo) > 0 and diff(hi) < 0:
        for _ in range(60):
            mid = np.sqrt(lo * hi)
            lo, hi = (mid, hi) if diff(mid) > 0 else (lo, mid)
        f = np.sqrt(lo * hi)
        Rf = R_layer(*ks[30], f * X0)
        print(f"30nm と 400nm の青さが入れ替わる量: X/X0 = {f:.1f}（そのときの 30nm の層の 550nm の体の反射 {Rf[i550]:.4f} = 紙の {Rf[i550]/Rg:.4f} 倍）")
    else:
        print(f"30nm と 400nm の入れ替わりは X/X0 = 1〜1024 の中に無い（差 {diff(lo):+.2f} → {diff(hi):+.2f}）")


for n_med, sat in [(1.0, False), (1.5, False), (1.5, True)]:
    run(n_med, sat)
