# 査読(a)への応答: 2定数 Kubelka–Munk の換算を、光子を一つずつ追う計算（モンテカルロ）と比べる
# 煤の粒の層（光学的厚さ tau、単散乱アルベド w、Henyey–Greenstein の非対称因子 g）を、
# 反射 Rg の完全拡散面（紙）の上に置く。光は上から拡散光で入る。層の厚さは 550nm で反射が紙の 0.53 倍になるよう二分法で決める
import numpy as np, miepython, colour, sys
nm = np.arange(400, 701, 10).astype(float); Rg = 0.85
D65 = colour.SDS_ILLUMINANTS['D65']
rng = np.random.default_rng(1)

def mc(tau, w, g, n=40000):
    # 戻り値: 層＋紙の反射率
    mu = np.sqrt(rng.random(n))                      # 拡散光の入射（cos の分布 ∝ μ）
    z = np.zeros(n); wt = np.ones(n); alive = np.ones(n, bool); R = 0.0
    for _ in range(400):
        if not alive.any(): break
        idx = np.nonzero(alive)[0]
        s = -np.log(rng.random(idx.size))            # 次の衝突までの光学距離
        znew = z[idx] + s * mu[idx]                  # z は下向きに 0（上面）〜 tau（紙）
        up = znew < 0; down = znew > tau; inside = ~(up | down)
        R += wt[idx[up]].sum(); alive[idx[up]] = False
        # 紙に届いた: 確率 Rg で拡散反射して上向きに戻る（重みで扱う）
        di = idx[down]
        wt[di] *= Rg; z[di] = tau; mu[di] = -np.sqrt(rng.random(di.size))
        # 層の中で衝突: 吸収は重みで、散乱方向は HG
        ii = idx[inside]; z[ii] = znew[inside]; wt[ii] *= w
        if g == 0: ct = 2 * rng.random(ii.size) - 1
        else:
            t = (1 - g * g) / (1 - g + 2 * g * rng.random(ii.size))
            ct = (1 + g * g - t * t) / (2 * g)
        phi = 2 * np.pi * rng.random(ii.size); m0 = mu[ii]
        st = np.sqrt(np.maximum(0, 1 - ct * ct)); s0 = np.sqrt(np.maximum(0, 1 - m0 * m0))
        mu[ii] = m0 * ct + s0 * st * np.cos(phi)
        low = wt < 1e-4; alive &= ~low
    return R / n

def KS_km(qa, qsg, d):
    return 2 * qa / d, 0.75 * qsg / d
def R_km(K, S, X):
    S = np.maximum(S, 1e-12); aa = 1 + K / S; b = np.sqrt(aa * aa - 1)
    sh, ch = np.sinh(b * S * X), np.cosh(b * S * X)
    return (1 - Rg * (aa - b * ch / sh)) / (aa - Rg + b * ch / sh)
def lab(R):
    return colour.XYZ_to_Lab(colour.sd_to_XYZ(colour.SpectralDistribution(dict(zip(nm, R))), illuminant=D65) / 100)

print("径nm   KM: L* a* b*            光子追跡: L* a* b*")
for d in [30., 80., 300., 400., 600.]:
    qe, qs, qb, g = miepython.mie(1.95 - 0.79j, np.pi * d / nm)
    # KM
    K, S = KS_km(qe - qs, qs * (1 - g), d); lo, hi = 1e-9, 1e9
    for _ in range(200):
        X = np.sqrt(lo * hi)
        if R_km(K, S, X)[15] > 0.45: lo = X
        else: hi = X
    Lk = lab(R_km(K, S, X))
    # 光子追跡: 光学的厚さ tau(λ) = c·Qext(λ)/d（同じ粒の数）。c を 550nm で合わせる
    ext = qe / d; w = qs / qe
    lo, hi = 1e-4, 1e4
    for _ in range(30):
        c = np.sqrt(lo * hi)
        if mc(c * ext[15], w[15], g[15], 20000) > 0.45: lo = c
        else: hi = c
    Rm = np.array([mc(c * ext[i], w[i], g[i]) for i in range(nm.size)])
    Lm = lab(Rm)
    print(f"{d:5.0f}  {Lk[0]:6.2f} {Lk[1]:+5.2f} {Lk[2]:+6.2f}      {Lm[0]:6.2f} {Lm[1]:+5.2f} {Lm[2]:+6.2f}", flush=True)
