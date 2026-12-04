"""対照: 流量に依る非線形（剥離の閾値）を足した模型。avg_theorem_check.py から派生。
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


gamma, thc0, cap = 0.5, 1.5, 0.4


def sep_term(th, q):
    # 傾きが閾値 thc0/q を超えた所だけ、長さ l(Q) の核で上流へずれた溶解を足す（剥離・再付着の粗い代わり）
    l = 1.0 / q
    phi = np.sign(th) * np.minimum(np.maximum(np.abs(th) - thc0 / q, 0.0), cap)
    return (q**mq) * gamma * ik / (1 + ik * l) * np.fft.rfft(phi) * dealias


def rhs(th_hat, lin, nl_coef, qs=None):
    th = np.fft.irfft(th_hat, n=N)
    thx = np.fft.irfft(ik * th_hat, n=N)
    nl = np.fft.rfft(-th * thx) * dealias
    out = nl_coef * nl + lin * th_hat
    if qs is not None:
        for q, wgt in qs:
            out = out + wgt * sep_term(th, q)
    return out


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
        if mode == "base":
            qs = [(1.0, 1.0)]
        elif mode == "flood":
            qs = [(qf, 1.0)]
        elif mode == "avg":
            qs = [(1.0, 1 - f), (qf, f)]
        else:
            qs = [(qf, 1.0)] if (t % P) < f * P else [(1.0, 1.0)]
        k1 = rhs(th_hat, lin, c, qs)
        k2 = rhs(th_hat + 0.5 * dt * k1, lin, c, qs)
        k3 = rhs(th_hat + 0.5 * dt * k2, lin, c, qs)
        k4 = rhs(th_hat + dt * k3, lin, c, qs)
        th_hat = th_hat + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        if not np.all(np.isfinite(th_hat)):
            out.append((t, float("nan"), float("nan")))
            break
        if n % int(10 / dt) == 0:
            th = np.fft.irfft(th_hat, n=N)
            out.append((round(t, 2), round(centroid_wavelength(th_hat), 3), round(float(np.abs(th).max()), 4)))
    return out


if __name__ == "__main__":
    modes = sys.argv[1:] or ["base", "flood", "avg", "switch"]
    res = {}
    for m in modes:
        res[m] = run(m)
        print(m, res[m][-3:], flush=True)
    json.dump(res, open("data/avg_sep_check.json", "w"))
