"""平均化の収束の確かめ（agy の査読のつもりの指摘 12/4: 粗大化の前の有限時間で、周期 P → 0 で L2 誤差が減るか）。

Fowler 2025 の式 3.22 を次元に戻した模型:
  θ_T = v0(q) [ −θθ_x + β ik/(1+ik l) θ̂ − δ l k² θ̂ ]、l = 1/q、v0 = q^mq
平水 q=1、洪水 q=qf を時間の割合 f で周期 P ごとに切り替えた解と、時間平均の演算子の解を、
同じ初期値から t = T まで解いて、相対 L2 誤差 ‖θ_switch − θ_avg‖ / ‖θ_avg‖ を P ごとに出す。
流量の差を大きく（qf=4、v0 ∝ q²、洪水が時間の 10% で溶解の 64%）、積分因子つき RK4（線形の部分は指数で厳密）。
"""
import json
import sys

import numpy as np

beta, delta, mq = 0.5, 0.2, 2.0
qf, f = 4.0, 0.1
Lbox, N = 120.0, 4096
k = 2 * np.pi * np.fft.rfftfreq(N, d=Lbox / N)
ik = 1j * k
dealias = k < (2 / 3) * k.max()


def Lop(q):
    l = 1.0 / q
    return (q**mq) * (beta * ik / (1 + ik * l) - delta * l * k**2)


def nl(th_hat):
    th = np.fft.irfft(th_hat, n=N)
    thx = np.fft.irfft(ik * th_hat, n=N)
    return np.fft.rfft(-th * thx) * dealias


def step(th_hat, lin, c, dt):
    E2 = np.exp(lin * dt / 2)
    E = E2 * E2
    k1 = c * nl(th_hat)
    k2 = c * nl(E2 * (th_hat + 0.5 * dt * k1))
    k3 = c * nl(E2 * th_hat + 0.5 * dt * k2)
    k4 = c * nl(E * th_hat + dt * E2 * k3)
    return E * th_hat + dt / 6 * (E * k1 + 2 * E2 * (k2 + k3) + k4)


def solve(mode, T, P=None, dt=0.0025, seed=1):
    rng = np.random.default_rng(seed)
    th_hat = np.fft.rfft(1e-2 * rng.standard_normal(N)) * dealias
    Lb, Lf = Lop(1.0), Lop(qf)
    vb, vf = 1.0, qf**mq
    Lavg, vavg = (1 - f) * Lb + f * Lf, (1 - f) * vb + f * vf
    n = int(round(T / dt))
    if mode != "avg":
        nP, nf = int(round(P / dt)), int(round(f * P / dt))  # 洪水の長さはステップ数で数える（浮動小数点の剰余だと 1 ステップずれる）
        assert abs(nf / nP - f) < 1e-9, (P, nP, nf)
    for i in range(n):
        if mode == "avg":
            th_hat = step(th_hat, Lavg, vavg, dt)
        else:
            inflood = (i % nP) < nf
            th_hat = step(th_hat, Lf if inflood else Lb, vf if inflood else vb, dt)
    return np.fft.irfft(th_hat, n=N)


if __name__ == "__main__":
    T = float(sys.argv[1]) if len(sys.argv) > 1 else 6.0
    ref = solve("avg", T)
    out = {"T": T, "amp_avg": float(np.sqrt(np.mean(ref**2))), "rows": []}
    print(f"T={T} 時間平均の解の振幅（二乗平均） {out['amp_avg']:.4f}", flush=True)
    for P in (2.0, 1.0, 0.5, 0.25, 0.1, 0.05):
        th = solve("switch", T, P=P)
        err = float(np.linalg.norm(th - ref) / np.linalg.norm(ref))
        out["rows"].append({"P": P, "rel_L2": err})
        print(f"P={P:<5} 相対 L2 誤差 {err:.4f}", flush=True)
    json.dump(out, open(f"data/avg_converge_T{T:g}.json", "w"))
