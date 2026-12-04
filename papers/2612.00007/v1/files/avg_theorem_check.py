"""命題の数値の確かめ: 流量が線形の項にしか入らない模型（Fowler 2025 の式 3.22 を次元に戻したもの）で、
流量を速く切り替えた場合と、時間平均した演算子の場合とで、選ばれる波長が同じになるか。

  θ_T = v0(Q) [ −θ θ_x + β ik/(1+ik l(Q)) θ̂ − δ l(Q) k² θ̂ ]   （右の二項はフーリエ空間）
  l(Q) = l0 / q、v0(Q) = q^mq、q = Q/Q0

比べるもの（同じ初期値・同じ乱数）:
  base   : 平水 q=1 だけ
  flood  : 洪水 q=qf だけ
  switch : 平水と洪水を周期 P で切り替え（洪水は時間の割合 f）
  avg    : 時間平均の演算子（⟨v0⟩ の非線形項 + ⟨v0 L_Q⟩）
  switch_nl: 対照。非線形の項に流量依存を入れた模型（−θθ_x を −θθ_x / l(Q)·l0 にする: 剥離の長さが流量で縮む型の粗い代わり）
出力: 時刻ごとの、h の振幅スペクトルの重心の波長。
"""
import json
import sys

import numpy as np

beta, delta, mq = 0.5, 0.1, 1.0
qf, f = 2.0, 0.1  # 洪水は平水の2倍、時間の10%
Lbox, N = 120.0, 4096
x = np.arange(N) * Lbox / N
k = 2 * np.pi * np.fft.rfftfreq(N, d=Lbox / N)
ik = 1j * k
dealias = k < (2 / 3) * k.max()


def Lop(q):
    l = 1.0 / q
    return (q**mq) * (beta * ik / (1 + ik * l) - delta * l * k**2)


def rhs(th_hat, lin, nl_coef):
    th = np.fft.irfft(th_hat, n=N)
    thx = np.fft.irfft(ik * th_hat, n=N)
    nl = np.fft.rfft(-th * thx) * dealias
    return nl_coef * nl + lin * th_hat


def centroid_wavelength(th_hat):
    # h_x ≈ θ（小さい傾き）→ ĥ = θ̂/(ik)
    with np.errstate(divide="ignore", invalid="ignore"):
        hh = np.where(k > 0, np.abs(th_hat / np.where(k > 0, ik, 1)), 0.0)
    P = hh**2
    kc = np.sum(k * P) / np.sum(P)
    return 2 * np.pi / kc


def run(mode, T=400.0, dt=0.005, P=1.0, seed=1):
    rng = np.random.default_rng(seed)
    th_hat = np.fft.rfft(1e-3 * rng.standard_normal(N)) * dealias
    Lb, Lf = Lop(1.0), Lop(qf)
    vb, vf = 1.0, qf**mq
    Lavg = (1 - f) * Lb + f * Lf
    vavg = (1 - f) * vb + f * vf
    out = []
    nsteps = int(T / dt)
    for n in range(nsteps):
        t = n * dt
        if mode == "base":
            lin, c = Lb, vb
        elif mode == "flood":
            lin, c = Lf, vf
        elif mode == "avg":
            lin, c = Lavg, vavg
        elif mode in ("switch", "switch_nl"):
            inflood = (t % P) < f * P
            lin, c = (Lf, vf) if inflood else (Lb, vb)
            if mode == "switch_nl":
                c = c * (qf if inflood else 1.0)  # 非線形の項の強さが流量に依る対照
        # RK4
        k1 = rhs(th_hat, lin, c)
        k2 = rhs(th_hat + 0.5 * dt * k1, lin, c)
        k3 = rhs(th_hat + 0.5 * dt * k2, lin, c)
        k4 = rhs(th_hat + dt * k3, lin, c)
        th_hat = th_hat + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        if not np.all(np.isfinite(th_hat)):
            out.append((t, float("nan"), float("nan")))
            break
        if n % int(10 / dt) == 0:
            th = np.fft.irfft(th_hat, n=N)
            out.append((round(t, 2), round(centroid_wavelength(th_hat), 3), round(float(np.abs(th).max()), 4)))
    return out


if __name__ == "__main__":
    if sys.argv[1:2] == ["periods"]:
        # 切り替えの周期を短くすると avg に近づくか（乱数3通り）
        res = {}
        for seed in (1, 2, 3):
            for P in (1.0, 0.2):
                r = run("switch", P=P, seed=seed)[-1]
                res[f"switch P={P} seed={seed}"] = r
                print(f"switch P={P} seed={seed}", r, flush=True)
            r = run("avg", seed=seed)[-1]
            res[f"avg seed={seed}"] = r
            print(f"avg seed={seed}", r, flush=True)
        json.dump(res, open("data/avg_theorem_periods.json", "w"))
        sys.exit()
    modes = sys.argv[1:] or ["base", "flood", "avg", "switch", "switch_nl"]
    res = {}
    for m in modes:
        res[m] = run(m)
        print(m, res[m][-3:], flush=True)
    json.dump(res, open("data/avg_theorem_check.json", "w"))
