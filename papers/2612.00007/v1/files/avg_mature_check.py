"""対照2（成熟した壁）: 波長を選ぶ不安定の項が、剥離の起きる流れ（q·A > A_sep、A は傾きの二乗平均）でだけ働く模型。
平水は −θθ_x（一様な法線方向の後退に当たる）と拡散だけ。avg_theorem_check.py から派生。初期値は閾値なしの平水だけで t=100 まで育てた飽和した壁。
命題の数値の確かめ: 流量が線形の項にしか入らない模型（Fowler 2025 の式 3.22 を次元に戻したもの）で、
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

import os
beta, delta, mq = 0.5, 0.1, float(os.environ.get("MQ", "1.0"))
qf, f = 2.0, 0.1  # 洪水は平水の2倍、時間の10%
Lbox, N = 120.0, 4096
x = np.arange(N) * Lbox / N
k = 2 * np.pi * np.fft.rfftfreq(N, d=Lbox / N)
ik = 1j * k
dealias = k < (2 / 3) * k.max()


A_SEP = 1.5


def Lparts(q):
    l = 1.0 / q
    return (q**mq) * beta * ik / (1 + ik * l), -(q**mq) * delta * l * k**2


def Lop_gated(q, A):
    inst, diff = Lparts(q)
    return (inst if q * A > A_SEP else 0.0) + diff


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
    # 初期値: 閾値なしの平水だけで t=100 まで育てて飽和した壁（平水が作った模様）
    th_hat = np.fft.rfft(1e-3 * rng.standard_normal(N)) * dealias
    inst, diff = Lparts(1.0)
    for _ in range(int(100 / dt)):
        k1 = rhs(th_hat, inst + diff, 1.0)
        k2 = rhs(th_hat + 0.5 * dt * k1, inst + diff, 1.0)
        k3 = rhs(th_hat + 0.5 * dt * k2, inst + diff, 1.0)
        k4 = rhs(th_hat + dt * k3, inst + diff, 1.0)
        th_hat = th_hat + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
    global A_SEP
    A0 = float(np.sqrt(np.mean(np.fft.irfft(th_hat, n=N) ** 2)))
    A_SEP = 1.5 * A0  # 平水（q=1）は閾値の下、洪水（q=2）は上になるように、初期の振幅に合わせる
    print("初期値（平水で t=100）: 波長", round(centroid_wavelength(th_hat), 2),
          "振幅", round(float(np.sqrt(np.mean(np.fft.irfft(th_hat, n=N) ** 2))), 3), flush=True)
    vb, vf = 1.0, qf**mq
    vavg = (1 - f) * vb + f * vf
    out = []
    nsteps = int(T / dt)
    for n in range(nsteps):
        t = n * dt
        A = float(np.sqrt(np.mean(np.fft.irfft(th_hat, n=N) ** 2)))
        Lb, Lf = Lop_gated(1.0, A), Lop_gated(qf, A)
        if mode == "base":
            lin, c = Lb, vb
        elif mode == "flood":
            lin, c = Lf, vf
        elif mode == "avg":
            lin, c = (1 - f) * Lb + f * Lf, vavg
        else:
            inflood = (t % P) < f * P
            lin, c = (Lf, vf) if inflood else (Lb, vb)
        # RK4
        # 積分因子つき RK4（線形の部分は対角なので指数で厳密に解く。洪水の溶解を強めると陽解法では硬すぎる）
        E2 = np.exp(lin * dt / 2)
        E = E2 * E2
        zero = np.zeros_like(lin)
        k1 = rhs(th_hat, zero, c)
        k2 = rhs(E2 * (th_hat + 0.5 * dt * k1), zero, c)
        k3 = rhs(E2 * th_hat + 0.5 * dt * k2, zero, c)
        k4 = rhs(E * th_hat + dt * E2 * k3, zero, c)
        th_hat = E * th_hat + dt / 6 * (E * k1 + 2 * E2 * (k2 + k3) + k4)
        if not np.all(np.isfinite(th_hat)):
            out.append((t, float("nan"), float("nan")))
            break
        if n % int(10 / dt) == 0:
            th = np.fft.irfft(th_hat, n=N)
            out.append((round(t, 2), round(centroid_wavelength(th_hat), 3), round(float(np.sqrt(np.mean(th**2))), 4)))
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
        json.dump(res, open("data/avg_mature_periods.json", "w"))
        sys.exit()
    modes = sys.argv[1:] or ["base", "flood", "avg", "switch", "switch_nl"]
    res = {}
    for m in modes:
        res[m] = run(m)
        print(m, res[m][-3:], flush=True)
    json.dump(res, open(f"data/avg_mature_check_mq{mq:g}.json", "w"))
